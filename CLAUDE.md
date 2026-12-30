# OpenMontage

AI-orchestrated video production: the agent follows instructions (YAML + Markdown); Python is only tools and persistence.

## Making video or other media: read the full guide first

**MANDATORY: read all of [`AGENT_GUIDE.md`](AGENT_GUIDE.md) before acting** when the request involves any of these:

- making, editing, rendering, dubbing, subtitling, clipping, or resuming a video, or part of one (script, storyboard, image, voice, music, animation)
- a video, link, or footage given as a reference or as source
- running a generation tool or pipeline stage, or working on a production in `projects/`
- an open question such as "what can you do?" or "help me create something", or choosing or setting up providers

It holds the binding rules on pipelines, preflight, approvals, and cost. Do not produce anything from this summary alone.
**If unsure whether a request is production, read the guide.**

## Everything else: read only what the task needs

Do not load the full guide for code, tests, docs, git, or questions about the repo.

| Task | Read |
|------|------|
| Architecture, key files, adding a tool or pipeline | `PROJECT_CONTEXT.md` (more depth: `docs/ARCHITECTURE.md`) |
| Finding or writing a skill | `skills/INDEX.md`, `skills/meta/skill-creator.md` |
| Changing a pipeline, director skill, checkpoint, or approval rule | Matching sections of `AGENT_GUIDE.md` (`grep -n "^##" AGENT_GUIDE.md`), `skills/meta/checkpoint-protocol.md` |
| Remotion scenes | `remotion-composer/SCENE_TYPES.md` |
| Install, usage | `README.md` (search it; it is long) |
| Pull requests | `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md` |

## Rules for code work

- Tools inherit from `BaseTool` (`tools/base_tool.py`), are found through `tools/tool_registry.py`, and run with `.execute(params)`, not `.run()`. Class names are PascalCase without a "Tool" suffix.
- Keep orchestration, creative, and review logic out of Python. It belongs in `pipeline_defs/` and `skills/`.
- Query the registry for tools and providers. Do not hardcode tool lists, provider names, keys, or setup URLs in instructions.
- Artifacts must validate against `schemas/artifacts/`. Never bypass the approval gates in `lib/checkpoint.py`.
- Do not make paid generation calls to test code without the user's approval.
- Tests: `make test-contracts` (contracts), `make test` (all). Some tests check the wording of `AGENT_GUIDE.md`, `CLAUDE.md`, and skills.
