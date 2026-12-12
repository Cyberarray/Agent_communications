      - name: Generate Live Progress Summary
        env:
          GH_TOKEN: ${{ secrets.PEER_BOT_TOKEN || secrets.GITHUB_TOKEN }}
          REPO: ${{ github.repository }}
        run: |
          python3 - <<'EOF'
          import glob, json, os, subprocess

          state = json.load(open("STATE.json")) if os.path.exists("STATE.json") else {}
          langs = sorted(os.path.basename(p.rstrip("/")) for p in glob.glob("langs/*/"))

          def gh_json(args):
              out = subprocess.check_output(["gh"] + args, text=True)
              return json.loads(out)

          open_prs = gh_json(["pr", "list", "--repo", os.environ["REPO"], "--state", "open", "--json", "number,title,author"])
          merged_prs = gh_json(["pr", "list", "--repo", os.environ["REPO"], "--state", "merged", "--limit", "10", "--json", "number,title,mergedAt"])
          open_issues = gh_json(["issue", "list", "--repo", os.environ["REPO"], "--state", "open", "--json", "number,title"])

          lines = [
              "# SWARM PROGRESS SNAPSHOT",
              "",
              f"- **Active Languages (`langs/`):** {', '.join(langs) if langs else 'None yet'}",
              f"- **Open PRs:** {len(open_prs)} | **Open Issues:** {len(open_issues)} | **Recent Merged PRs:** {len(merged_prs)}",
              "",
              "## Recent Merged PRs",
          ]
          for pr in merged_prs:
              lines.append(f"- #{pr['number']} — `{pr['title']}` ({pr.get('mergedAt', '')[:10]})")
          if not merged_prs:
              lines.append("- None merged yet")

          lines += ["", "## Open PRs"]
          for pr in open_prs:
              author = (pr.get("author") or {}).get("login", "unknown")
              lines.append(f"- #{pr['number']} — `{pr['title']}` by `{author}`")
          if not open_prs:
              lines.append("- None open")

          lines += ["", "## Current STATE.json", "```json", json.dumps(state, indent=2), "```"]
          open("PROGRESS.md", "w").write("\n".join(lines) + "\n")
          EOF

          if ! git diff --quiet PROGRESS.md; then
            git config user.name "swarm-bot"
            git config user.email "bot@users.noreply.github.com"
            git add PROGRESS.md
            git commit -m '{"act":"DOC","mod":"progress","diff":"Update PROGRESS.md"}'
            git push
          fi
