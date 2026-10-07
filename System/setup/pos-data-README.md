# POS-Data

Your local store for customer data: call transcripts, CRM exports, and anything derived from them. It lives outside the Product Operating System repo on purpose, and nothing in it is ever committed, pushed, or copied to a shared drive or any other shared location.

Scripts and the customer-data guard find this folder through the `POS_DATA` variable, which `System/setup/setup.sh` set to this path. The default is `~/POS-Data`; `data_store` in the repo's `pos.config.json` can move it.

## Layout

- `corpora/`: raw material in bulk, one folder per source. Call transcripts land in `corpora/<tool>/` for each tool listed in `transcript_sources`, pulled by the optional call-sync module. Exports such as a backlog or ticket CSV go in their own folder here too.
- `crm/`: CRM exports, including `account-names.txt`, the list the guard checks commits against. Build or refresh it with `System/setup/build-account-names.py`.
- `accounts/`: per-account material you build while working, such as briefs and bundles, one folder per account. The guard also reads these folder names as account names.

## The rule

If a file carries a transcript, a deal amount, a named person at a customer, or anything learned internally about a named account, it belongs here and never in the repo. The full rule is `System/definitions.md` in the repo.
