# Places feed (KOH NOMAD)

Public venue facts only (name, address, city, public website/Instagram, public source link). No personal data, no private contacts.

koh-nomad.app reads `index.json` about once an hour and imports every batch listed there automatically: no Publish, no click.

Add a day: write `<YYYY-MM-DD>-<name>.json` (same format as the other files, `"command": "social_saved_sync"`), then add its id at the end of `batches` in `index.json`.
A place goes live when `confidence` is `HIGH` with an address and an https `verificationUrl`. Status: https://koh-nomad.app/api/internal/founder-batches (`feed`).
