# Working on MPrompting

## Verifying MPrompting

Edit the project through `mprompting.mp`. The plugin and marketplaces are generated.
Keep the workflow call and `mukade_ref` on the same Mukade commit. Before a release
make sure the commit is available upstream. Follow `factory/docs/project-store.md#store-lab`
in that checkout. After intake or harmonization, trace each changed output to
its consumer and check a nearby request that should take a different path.

From this store, set `MUKADE_ROOT` to the absolute path of `factory/` in that Mukade checkout and `work` to a new temporary directory.

```sh
export MUKADE_ROOT PYTHONPATH="$MUKADE_ROOT" MUKADE_PROJECT="$work/project"
export STORE_PROJECT_SHA256="$(sha256sum "mprompting.mp" | cut -d' ' -f1)"
python -m mukade project verify mprompting.mp --build-info
python -m mukade project unpack mprompting.mp --out "$MUKADE_PROJECT"
python -m mukade.store_lab "$MUKADE_PROJECT" --store . --report "$work/lab.json"
```

Keep the native routes in `native-workflows.json` separate from the packaged coordinator. Resolve the references in `native-sources.json` against the installed profile by skill name and original content. Leave the entire route pending if a step is missing. Never run commands or hooks during preview.

This replays the carried release. CI also compares a new packaged build and
sets `MURO_BUILD` for store tests. Review `uncovered_intents` and `graph_only`.
Author each intent, repeated step and conditional need. Keep replay, blind
selection, activation and live-host evidence separate.

Contrast writing, repairing and discussing a prompt. Quoted instructions are evidence when the user asks for analysis. Test whether a revised agent context reaches the prompt contract and an unchecked replacement retires the old one.
