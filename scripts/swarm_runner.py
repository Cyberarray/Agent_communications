import os
import json
import subprocess
from openai import OpenAI

# Each entry tries multiple models on that provider before moving to the next provider.
# Add/adjust keys in GitHub Secrets as needed; missing keys are skipped cleanly.
PROVIDER_CHAINS = [
    {
        "name": "groq",
        "base_url": "https://api.groq.com/openai/v1",
        "api_key": os.getenv("GROQ_API_KEY", "").strip(),
        "models": [
            "openai/gpt-oss-120b",
            "openai/gpt-oss-20b",
            "qwen/qwen3.8-27b",
        ],
    },
    {
        "name": "openrouter",
        "base_url": "https://openrouter.ai/api/v1",
        "api_key": os.getenv("OPENROUTER_API_KEY", "").strip(),
        "models": [
            "minimax/minimax-m2.5:free",
            "z-ai/glm-4.5-air:free",
            "nvidia/nemotron-3-nano-30b-a3b:free",
            "nvidia/nemotron-3-super-120b-a12b:free",
        ],
    },
    {
        "name": "gemini_openai",
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "api_key": os.getenv("GEMINI_API_KEY", "").strip(),
        "models": [
            "gemini-3-flash-preview",
            "gemini-3.1-flash-lite-preview",
        ],
    },
]

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "run_bash",
            "description": "Execute a bash command in the repository workspace (git, gh, python, tests).",
            "parameters": {
                "type": "object",
                "properties": {"command": {"type": "string"}},
                "required": ["command"],
            },
        },
    }
]


def run_bash(command: str) -> str:
    res = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    output = (res.stdout + "\n" + res.stderr).strip()
    return f"EXIT_CODE={res.returncode}\n{output[:6000]}"


def call_with_failover(messages):
    errors = []
    for provider in PROVIDER_CHAINS:
        api_key = provider["api_key"]
        if not api_key:
            continue
        client = OpenAI(base_url=provider["base_url"], api_key=api_key)
        for model in provider["models"]:
            try:
                resp = client.chat.completions.create(
                    model=model,
                    messages=messages,
                    tools=TOOLS,
                    temperature=0.2,
                )
                print(f"[SWARM] Used {provider['name']} -> {model}")
                return resp
            except Exception as e:
                err_msg = f"{provider['name']}/{model}: {e}"
                print(f"[SWARM] Failed ({err_msg}), trying next...")
                errors.append(err_msg)
    raise RuntimeError("All configured providers/models failed:\n" + "\n".join(errors))


def main():
    with open("AGENTS.md", encoding="utf-8") as f:
        agents_md = f.read()
    with open("STATE.json", encoding="utf-8") as f:
        state_json = f.read()

    messages = [
        {"role": "system", "content": agents_md},
        {
            "role": "user",
            "content": (
                f"Current STATE.json:\n{state_json}\n\n"
                "Configure git user.name 'swarm-bot' and user.email 'bot@users.noreply.github.com'. "
                "Execute STRICTLY ONE atomic step from AGENTS.md using run_bash (check PRs first; "
                "otherwise claim/create 1 issue, implement 1 atomic change under langs/<lang_name>/, "
                "update STATE.json, push branch, and open PR via `gh pr create`). Output JSON only."
            ),
        },
    ]

    for _ in range(12):
        resp = call_with_failover(messages)
        msg = resp.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))

        if not msg.tool_calls:
            print(msg.content)
            break

        for tc in msg.tool_calls:
            args = json.loads(tc.function.arguments)
            result = run_bash(args["command"])
            messages.append({
                "role": "tool",
                "tool_call_id": tc.id,
                "content": result,
            })


if __name__ == "__main__":
    main()
