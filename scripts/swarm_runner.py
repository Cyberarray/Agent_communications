import os
import json
import subprocess
from openai import OpenAI

PROVIDERS = [
    {
        "name": "groq",
        "base_url": "https://api.groq.com/openai/v1",
        "api_key": os.getenv("GROQ_API_KEY"),
        "model": "openai/gpt-oss-120b",
    },
    {
        "name": "gemini",
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "api_key": os.getenv("GEMINI_API_KEY"),
        "model": "gemini-2.5-flash",
    },
    {
        "name": "openrouter",
        "base_url": "https://openrouter.ai/api/v1",
        "api_key": os.getenv("OPENROUTER_API_KEY"),
        "model": "google/gemma-4-31b-it:free",
    },
    {
        "name": "kilo_fallback",
        "base_url": "https://api.kilo.ai/api/gateway",
        "api_key": "anonymous",
        "model": "minimax/minimax-m2.5:free",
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
    for p in PROVIDERS:
        if not p["api_key"]:
            continue
        try:
            client = OpenAI(base_url=p["base_url"], api_key=p["api_key"])
            resp = client.chat.completions.create(
                model=p["model"],
                messages=messages,
                tools=TOOLS,
                temperature=0.2,
            )
            print(f"[SWARM] Used provider: {p['name']} ({p['model']})")
            return resp
        except Exception as e:
            print(f"[SWARM] Provider {p['name']} failed ({e}), failing over...")
    raise RuntimeError("All free providers exhausted or failed.")

def main():
    with open("AGENTS.md") as f:
        agents_md = f.read()
    with open("STATE.json") as f:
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

    for _ in range(12):  # Max 12 tool turns per workflow run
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
