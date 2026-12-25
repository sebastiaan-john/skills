# Skills repo

Source for the skills, agents and global instructions installed on every machine. `README.md` covers the layout, install and editing.

- `global/AGENTS.md` and `global/CLAUDE.md` are the source of the global instructions. Every session already loads the installed copy, so edit them here and don't import them from this file.
- Edit the source, then run `./install.sh`. The next install overwrites an edit made under `~/.agents`.
- Run `heavy python3 -B -m unittest discover -s tests -v` and `bash -n install.sh` before a commit.
- `main` is the integration branch. After a merge, `sync-skills` rolls it out to the other machines.
