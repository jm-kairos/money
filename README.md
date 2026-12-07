# Money

A lean, single-file monthly finance app: income, expenses vs budget per category, savings & investing vs target,
account balances, net worth and a 12-month overview. No framework, no build, no server, no tracking.

**Open:** https://jm-kairos.github.io/money/ (or download `index.html` and double-click it).

## Your data
- Without sync, data stays in your browser (`localStorage`); use **Backup / Restore** to move it.
- **Sync (optional):** keep your data in **your own private GitHub repo**. Create a fine-grained token
  (GitHub → Settings → Developer settings → Fine-grained tokens) with access to **only** that repo and
  **Contents: Read and write**, then paste it in **Setup → Sync**. The token stays in your browser and is only sent
  to `api.github.com`. The app loads the latest data on open/focus, saves ~1.5 s after each edit and asks before
  overwriting changes made on another device.
- **DEGIRO import (optional):** *Import DEGIRO CSV* reads DEGIRO's Transactions/Portfolio exports in the browser.
  It fills each month's net amount invested (buys − sells, fees included) and the broker balance.

This repository contains code only, never personal data.
