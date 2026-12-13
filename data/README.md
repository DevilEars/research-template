# Data

Sources, licences and terms for datasets used in this project.

- Public omics data must be downloaded at runtime; never committed.
- Record every download in `data/raw/MANIFEST.json` (URL, date, SHA-256).
- Processed data lives under `data/processed/` and is also never committed.
- Check licences before use. Example entry in `config.yaml` is a placeholder.

See `config.yaml` for the current dataset list. Analyses change through config, never by copying scripts.
