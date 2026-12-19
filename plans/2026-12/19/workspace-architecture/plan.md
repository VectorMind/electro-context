# Workspace architecture

Make electro-context the centre for everything built, give all repositories one small front door, and retire what duplicates it. The evidence is in the [assessment](assessment.md).

**State:** proposal for discussion. No restructuring has started.

## Proposed structure

![The .agents folder becomes the front door to four areas: shared tools, electro-context, the website and private records. Each has one storage home.](target-map.svg)

| Area | Role | Does not hold |
| --- | --- | --- |
| `~/.agents` | Workspace list, shared rules, skills | Python environment, project knowledge |
| electro-context | Projects that combine electronics, software, robotics or 3D printing: manifest, spec, plans, decisions | Firmware, app or CAD source, private records |
| Tool repositories | One installable command each: `cadcon`, `audiocon`, `even`, `charctx` | Project decisions |
| Website | Public page for each project | Open questions, working notes |
| Private repositories | Personal records and finance | Anything public |
| Google Drive | Evidence, photos and print files, one folder per project | Code |
| OneDrive | Original records, large archives | Active project work |
| `C:\Projects` | Frozen archive | New work |

## Steps

Each step is useful alone, and the order matters only for step 1.

### 1. Save the work at risk

- Move the whale CAD code from `.cache/whale-shape` to `model-projects/nfc-reader/`, and correct the links in the enclosure documents.
- Review, commit and push `model-projects`, `audio-context`, `nfc-reader-android` and `astro-home-control`.
- Change the cache rule: once a document cites a script, or a print or deployment depends on it, the script moves to a repository.

**Done when** the whale STL files can be rebuilt from a fresh checkout and the four repositories are clean.

### 2. Build the front door

- Add `workspaces.yaml` to `~/.agents`: name, path per machine, role, private or public, command, former names.
- Write the shared rules once: plan layout, diagrams, cache promotion, Git, and privacy. Keep them to one page.
- Point `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md` at that page.
- Remove the copied rules from each repository when it is next worked on. Keep only what is specific to it.

**Done when** a new session in any repository can find any other one, and both agents follow the shared rules.

### 3. Repair the links

- Fix the stale references listed in the assessment.
- Add a small check script that reports manifest paths that do not resolve, uncommitted or unpushed work, and cache paths cited in documents.
- Let the same script print all open plans from every repository in one list.

**Done when** the check reports no broken links.

### 4. Retire the shared Python environment

- Install the tool commands with `uv tool install --editable`, so they run from any folder.
- Move `flat-cost-manager` to its own environment.
- Remove the two skills and the `.venv` from `~/.agents`. Add a skill only for a workflow that has been repeated.

**Done when** nothing refers to `.agents/.venv`.

### 5. Rescue and freeze `C:\Projects`

- Confirm the list of your own work in the assessment.
- Copy recordings and captures to the matching Drive project folder, and board designs and code to a repository.
- Record the vendor SDK names, versions and download links in one file.
- Decide separately whether to delete the vendor material. Nothing is deleted as part of this plan.

**Done when** everything on the confirmed list has a second copy, verified by checksum.

### 6. Bring in older projects on demand

Add a project to electro-context when you next work on it, starting with its manifest and a short spec that links to what exists. Rovi is the best first candidate because it is the most scattered. The Thread sensor tag is next.

## Not proposed

- Merging repositories, or moving the folders in `C:\dev`. The current organization folders match GitHub and the paths work.
- Renaming old plan folders to one layout. Only new plans need to follow it.
- Moving private records into electro-context.

## Decisions

| ID | Question | Recommendation |
| --- | --- | --- |
| D1 | What is the scope of electro-context? | Everything you build. Private records stay out. |
| D2 | Where does the workspace list live? | `~/.agents`, since both agents can reach it from any repository. If that repository is public, keep private entries in an ignored local file. |
| D3 | Where does the whale CAD code go? | `model-projects`, next to the manta. Its manifest entry already points there. |
| D4 | Which plan layout is the standard? | `plans/YYYY-MM/DD/<topic>/`, used by the most active repositories. |
| D5 | What happens to the 38 GB of Yahboom material? | Keep it until Rovi has a manifest, then decide. |
| D6 | Does `omni` need the same setup? | Give `workspaces.yaml` a path column per machine now, and fill in `omni` when you next use it. |
