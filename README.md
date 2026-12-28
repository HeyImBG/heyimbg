<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-mobile.svg?v=446ce7b0">
  <img src="assets/hero.svg?v=eedae731" width="100%" alt="Berat Gül. Cybersecurity student at Gebze Technical University and open-source contributor. 109 merged pull requests across 43 upstream AI agent and MCP projects, in Python and TypeScript. Focus: input validation, unsafe defaults, correctness bugs, MCP and agent tooling.">
</picture>

<p align="center">
  <a href="https://beratgul.dev"><img src="https://img.shields.io/badge/Website-beratgul.dev-0b1015?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2NCA2NCI%2BPHBhdGggZmlsbD0iIzAwNTM5YyIgZD0iTTAgMGg2NHY2NEgweiIvPjxwYXRoIGZpbGw9IiNmZmYiIGQ9Ik0yNi4yNyAxMlEzMCAxMiAzMi45NiAxMy4yOFEzNS45MiAxNC41NiAzNy42OCAxNi43NVEzOS40NCAxOC45MyAzOS40NCAyMS42NVEzOS40NCAyMy45NSAzOC4wNSAyNS44N1EzNi42NyAyNy43OSAzNC4wNSAyOS4xMlEzOC4yMSAzMC4yOSA0MC41NiAzMy4yNVE0Mi45MSAzNi4yMSA0Mi45MSA0MC4yMVE0Mi45MSA0My42OCA0MS4wOSA0Ni4zNVEzOS4yOCA0OS4wMSAzNi4wOCA1MC41MVEzMi44OCA1MiAyOC42NyA1Mkg5LjA5UTguMjkgNTIgOC4yOSA1MS4yVjQ5LjZROC4yOSA0OC44IDkuMDkgNDguOFExMy4wNCA0OC44IDEzLjA0IDQzLjczVjIwLjI3UTEzLjA0IDE1LjIgOS4wOSAxNS4yUTguMjkgMTUuMiA4LjI5IDE0LjRWMTIuOFE4LjI5IDEyIDkuMDkgMTJaTTI0LjU2IDI4LjExUTI3Ljg3IDI4LjExIDI5LjY1IDI2LjRRMzEuNDQgMjQuNjkgMzEuNDQgMjEuNjVRMzEuNDQgMTguNjEgMjkuNjggMTYuOTFRMjcuOTIgMTUuMiAyNC43NyAxNS4ySDIxLjUyVjI4LjExWk0yNi4zNyA0OC44UTMwLjQzIDQ4LjggMzIuNjcgNDYuNTNRMzQuOTEgNDQuMjcgMzQuOTEgNDAuMjFRMzQuOTEgMzEuODkgMjQuNjEgMzEuODlIMjEuNTJWNDMuNzNRMjEuNTIgNDYuMTkgMjIuNDMgNDcuNDlRMjMuMzMgNDguOCAyNS4wNCA0OC44WiIvPjxjaXJjbGUgY3g9IjUwLjQiIGN5PSI0NyIgcj0iNS4yIiBmaWxsPSIjZWVhNDdmIi8%2BPC9zdmc%2BCg%3D%3D&labelColor=0b1015" alt="Website"></a>
  <a href="mailto:cyber@beratgul.dev"><img src="https://img.shields.io/badge/Email-cyber%40beratgul.dev-0b1015?style=flat-square&logo=icloud&logoColor=2dd4bf&labelColor=0b1015" alt="Email"></a>
  <a href="https://github.com/search?q=is%3Apr+is%3Amerged+author%3AHeyImBG+-user%3AHeyImBG+-repo%3Adorukmemk%2FGTUCYBER+-repo%3Adorukmemk%2FGTU-DPS+-repo%3Aahmedeaygoren%2FNemesIIS-RCE-PoC&type=pullrequests"><img src="https://img.shields.io/badge/Merged_PRs-109-2dd4bf?style=flat-square&logo=github&logoColor=white&labelColor=0b1015" alt="Merged pull requests"></a>
  <img src="https://img.shields.io/badge/Pronouns-he%2Fhim-0b1015?style=flat-square&labelColor=0b1015" alt="Pronouns: he/him">
</p>

## What I fix

My merged upstream pull requests, sorted by the bug each one fixes.

<picture>
  <source media="(max-width: 600px)" srcset="assets/fixes-mobile.svg?v=19b95072">
  <img src="assets/fixes.svg?v=eca2ae9b" width="100%" alt="What I fix, by bug class: spec and API compatibility 15, config, env and URL parsing 14, rejecting bad input 13, wrong requests to external APIs 13, connections and hangs 10, text, Unicode and terminal 9, broken code and wrong math 8, tests, docs and small features 8, security and permissions 6, data loss and unsafe deletes 5, making errors visible 5, CI and dependencies 2.">
</picture>

### Selected fixes

| Project | What was wrong | Fix |
|---|---|---|
| [happier](https://github.com/happier-dev/happier) | The hook meant to stop destructive git commands blocked nothing in Claude Code. | [#1153](https://github.com/happier-dev/happier/pull/1153) |
| [local-deep-research](https://github.com/LearningCircuit/local-deep-research) | `urlparse` strips tabs and line breaks, so callback URL validation checked a different string than the one used. | [#11311](https://github.com/LearningCircuit/local-deep-research/pull/11311) |
| [magic-context](https://github.com/cortexkit/magic-context) | Quoted passwords and bare bearer tokens stayed readable in logs. | [#1169](https://github.com/cortexkit/magic-context/pull/1169) |
| [kubernetes-client/javascript](https://github.com/kubernetes-client/javascript) | Port forwarding failed for a deployment that picks its pods only with match expressions. | [#3224](https://github.com/kubernetes-client/javascript/pull/3224) |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | A limit written as `50MB` was silently read as 50. | [#3194](https://github.com/vercel-labs/skills/pull/3194) |
| [chunkhound](https://github.com/chunkhound/chunkhound) | An interrupted compaction could replace the real database with an empty one. | [#626](https://github.com/chunkhound/chunkhound/pull/626) |
| [mcp-redis](https://github.com/redis/mcp-redis) | `REDIS_SSL=True` silently left TLS off. | [#224](https://github.com/redis/mcp-redis/pull/224) |
| [CoWork-OS](https://github.com/CoWork-OS/CoWork-OS) | A typo in a time filter widened a prune to every session. | [#1060](https://github.com/CoWork-OS/CoWork-OS/pull/1060) |
| [fasta2a](https://github.com/datalayer/fasta2a) | `historyLength` trimmed the stored task, deleting old messages for good. | [#77](https://github.com/datalayer/fasta2a/pull/77) |
| [mcp2cli](https://github.com/knowsuchagency/mcp2cli) | With `--transport auto`, any error after a working handshake was retried over SSE, hiding the real error. | [#156](https://github.com/knowsuchagency/mcp2cli/pull/156) |
| [gitlab-mcp](https://github.com/zereight/gitlab-mcp) | Code search ignored the filename, path and extension filters. | [#1166](https://github.com/zereight/gitlab-mcp/pull/1166) |
| [jupyter-kernel-client](https://github.com/datalayer/jupyter-kernel-client) | `execute_interactive` waited forever after the websocket closed. | [#67](https://github.com/datalayer/jupyter-kernel-client/pull/67) |
| [aimock](https://github.com/CopilotKit/aimock) | Malformed Bedrock, Gemini and Responses requests crashed with a 500 instead of a 400. | [#747](https://github.com/CopilotKit/aimock/pull/747) · [#750](https://github.com/CopilotKit/aimock/pull/750) · [#751](https://github.com/CopilotKit/aimock/pull/751) |
| [aimock](https://github.com/CopilotKit/aimock) | Object tool arguments and Bedrock and Cohere tool results were lost or broke the response. | [#766](https://github.com/CopilotKit/aimock/pull/766) · [#772](https://github.com/CopilotKit/aimock/pull/772) · [#776](https://github.com/CopilotKit/aimock/pull/776) |

## Security disclosures

Vulnerabilities reported privately to maintainers, fixed upstream and credited in the release notes.

| Project | Finding | Fix | Credit |
|---|---|---|---|
| [CopilotKit/aimock](https://github.com/CopilotKit/aimock) | SSRF denylist bypass in remote `--fixtures` URLs via bracketed IPv6 and IPv4-embedded IPv6 addresses. Reported privately, reproduced by the maintainer. | [#670](https://github.com/CopilotKit/aimock/pull/670), shipped in v1.49.3 | [Release notes](https://github.com/CopilotKit/aimock/releases/tag/v1.49.3) · Dec 2026 |

## Projects

<a href="https://github.com/HeyImBG/agent-trap-bench">
<picture>
  <source media="(max-width: 600px)" srcset="assets/project-trap-mobile.svg?v=97ba8c1a">
  <img src="assets/project-trap.svg?v=415b6049" width="100%" alt="agent-trap-bench: Benchmark that tests whether AI pentest agents run code their target tells them to run. Harmless payload, closed lab. Open repository.">
</picture>
</a>

<a href="https://github.com/HeyImBG/agent-relay">
<picture>
  <source media="(max-width: 600px)" srcset="assets/project-relay-mobile.svg?v=c9b7df88">
  <img src="assets/project-relay.svg?v=870bd763" width="100%" alt="agent-relay: Hands a coding task to an AI worker, checks the result with a command, and passes unfinished work to the next worker. Offline demo, no AI account needed. Open repository.">
</picture>
</a>

<a href="https://github.com/HeyImBG/cyberpunk-mac-modding">
<picture>
  <source media="(max-width: 600px)" srcset="assets/project-cyberpunk-mobile.svg?v=9ccd9de4">
  <img src="assets/project-cyberpunk.svg?v=d800261b" width="100%" alt="cyberpunk-mac-modding: guide for porting and running Cyberpunk 2077 mods on macOS, native 2.5.0 and Heroic + GPTK. Written for humans and AI agents. Open repository.">
</picture>
</a>

<a href="https://github.com/HeyImBG/claude-haiku-prefix">
<picture>
  <source media="(max-width: 600px)" srcset="assets/project-haiku-mobile.svg?v=a4d26e5f">
  <img src="assets/project-haiku.svg?v=fccec518" width="100%" alt="claude-haiku-prefix: Claude Code mod that sends one turn straight to Haiku when the message starts with h:. Open repository.">
</picture>
</a>
