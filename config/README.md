# Resolving workspace paths

Project manifests name a root and a relative path. For dev, drive_projects, onedrive and old_projects, read the TOML file named by ELECTRO_HOST_CONFIG if set. Otherwise read ~/.config/electro-context/host.toml if present. For each missing root use the value in host.example.toml on Windows. On other hosts set the roots to their local mount points. An explicitly selected missing config is a configuration error. Expand a leading ~ against the current user's home. Resolve the project root as the directory containing project.yaml.

Copy host.example.toml to the user config location to customize a machine. This convention can be followed directly by agents and later by Python tooling using tomllib. No config generation or Python install is needed for intake.

## What each computer has

`uv run python -m electro_context.host_inventory --fetch` writes the repositories, their commits and the local downloads of the computer it runs on to `hosts/<name>.md` and `.json` in `drive_projects`. It also writes `PROJECT-MAP.md` there, which shows every place of each project that has a manifest. `SDKS.md` there shows version and disk space of the vendor SDKs of all computers, see [sdks.md](sdks.md). It needs uv. Read those files to learn what another computer has, and check their date first.

## Checking dependencies

Vendor SDKs are in Linux or WSL, not on Windows. The rule and the places are in [sdks.md](sdks.md).

The Windows defaults are `C:/dev`, `~/My Drive/Projects`, `~/OneDrive` and `C:/Projects` for vendor kits and the Rovi robot material. The owner's old projects are in `onedrive` under `Projects`. See [host.example.toml](host.example.toml) for the format to use when a root differs on your machine.

When starting a handoff, resolve its manifest entries and check the required paths and files. A repository entry may provide a `clone_url` for restoring its checkout. An empty device Drive folder is valid until the task requires a specific evidence file. Create the project cache on first use and check planned outputs when their owning task produces them.
