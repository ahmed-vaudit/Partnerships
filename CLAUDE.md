# For Claude: helping someone use this repo

This repo holds templates for a team of Claude agents. People come here to understand the model or to take some of it.

## If they want to understand it
Start from `README.md`, then the matching guide in `docs/`. Say what is tested and what isn't, using the Status table.

## If they want to install something
1. Read `docs/06-setup.md`. Help them choose. If they're unsure, suggest `critic` or `starter`.
2. Ask only for what is missing: name, role, company, memory doc link. The `critic` bundle and single playbooks don't need the first three.
3. No memory doc? Offer to create one from `templates/memory-doc.md`.
4. Ask whether their tools differ from the `tools:` line in `agents/razor.md`. If so, change it in their copy and keep it read-only.
5. Help fill in `company-facts`, `market-watch`, `ideal-profile` or `sales-playbook` if their build includes them, and replace `skills/strategy-session/references/fintech-ai-startup.md` if they aren't one. Never invent the facts.
6. Build with `python3 scripts/build.py`. See `--help`.
7. Give them the file from `dist/`. They accept it themselves, then start a new chat.
8. Tell them which tools to connect, and offer the checks under "After you install".

## Rules
- Work in the person's own copy. Never commit or push their details.
- Never upload anything to GitHub without the repo owner's explicit approval.
- Take changes to the repo through the council (`skills/council/SKILL.md`) before asking the owner to approve an upload.
- `open-roles/` holds planned seats. Don't build or describe them as working agents.
- After changing the repo, run `scripts/test_repo.py` and `scripts/check_private.py`.
