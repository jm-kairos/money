# Money

A lean, single-file monthly finance app: income, expenses vs budget per category, savings & investing vs target,
account balances, net worth and a 12-month overview. No framework, no build, no server, no tracking.

**Open:** https://jm-kairos.github.io/money/ (any PC or phone), or download `index.html` and double-click it.

## First use on each device (once)
1. **Setup** → **Sync across devices**. Owner/repo defaults to `jm-kairos` / `money-data`, file `money-data.json` on `main`.
2. Paste a **fine-grained token**. To create it: GitHub → Settings → Developer settings → Fine-grained tokens → *Generate new token*:
   - Repository access: **Only select repositories →** your private data repo (`money-data`)
   - Repository permissions: **Contents → Read and write** (nothing else)
   - Expiration: up to 1 year. Keep it in a password manager and paste the same token on each device.
3. Press **Connect & sync**. The header shows `☁ synced HH:MM`.

Without sync, data stays in that browser only (`localStorage`). Use **Backup / Restore** to move it.

## Monthly routine (≈ 5 minutes, at month end)
1. **Month** tab → **Copy from <last month>**, then correct what changed.
2. Enter income, expenses per category, what you **saved & invested**, and the month-end **balances**.
3. Optional: **⬆ Import DEGIRO CSV** (top bar, every tab). DEGIRO → Inbox/Activity → *Transactions* or *Portfolio* → Export → CSV; you can select several files at once. They're read in the browser only.
   - **Transactions** → **Invested** for each month in the file: buys − sells, fees included. Overlapping exports are never double counted.
   - **Portfolio** → the **Investments (broker)** balance (holdings + broker cash) for the month of the file's date.

   A confirmation lists every change first.
4. Check the cards: savings target hit? Savings rate? Over budget (red bars)? Emergency-fund months?

Sync saves to GitHub about 1.5 s after each edit and loads the latest data when the app opens or regains focus. If two devices edited at the same time, it asks which version to keep.

## Where things live
| What | Where |
|---|---|
| App code (this repo, public, no data) | `index.html`, served by GitHub Pages from `main` |
| Your data (private) | `jm-kairos/money-data` → `money-data.json` |
| Token | Only in each browser's localStorage (`money.sync`). Use **Disconnect this device** on shared computers. |

## For agents / developers
- **Standalone project.** It must not depend on, link to, share files or data with, or be referenced from any other project or app (owner's decision).
- A single self-contained file: inline CSS/JS, no dependencies, strict CSP (`connect-src https://api.github.com` only), all user text escaped. Keep it lean: no frameworks, no build step.
- Data model: `{updated, settings:{incomes[], categories[{id,name,budget}], savings[{id,name,target}], accounts[{id,name,emergency}], emergencyMonths}, months:{"YYYY-MM":{income{}, expenses{}, saved{}, balances{}, note}}}`. Change it only with a migration in `load()`.
- Sync uses the GitHub Contents API: GET on load/focus (the newer `updated` wins), debounced PUT with `sha`, and a 409/422 conflict prompts the user.
- **Never commit personal amounts** (this repo is public; the defaults are generic). Edit `index.html`, test locally, then commit and push to `main` to deploy.
