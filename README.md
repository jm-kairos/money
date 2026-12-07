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
3. Choose a **passphrase** (≥ 8 characters). It encrypts the token in this browser (AES-GCM, PBKDF2 310k); it is never stored or sent anywhere.
4. Press **Connect & sync**. The header shows `☁ synced HH:MM`.

After that, each new browser session shows an **Unlock sync** bar: type the passphrase once. **Lock now** / **Disconnect this device** are in Setup.
Forgot the passphrase? Disconnect and connect again with the same token (data is safe on GitHub).

Without sync, data stays in that browser only (`localStorage`). Use **Backup / Restore** to move it.

## Monthly routine (≈ 5 minutes, at month end)
1. **Month** tab → **Copy empty fields from <last month>** (values you already typed are kept), then correct what changed.
2. Enter income, expenses per category, what you **saved & invested**, and the month-end **balances**. Both `1234,56` and `1.234,56` work; invalid amounts turn red and aren't saved.
3. Optional: **⬆ Import DEGIRO CSV** (top bar, every tab). DEGIRO → Inbox/Activity → *Transactions* or *Portfolio* → Export → CSV; you can select several files at once. They're read in the browser only.
   - **Transactions** → **Invested** for each month in the file: buys − sells, fees included. Fills are remembered, so separate or overlapping exports add up correctly and are never double counted.
   - **Portfolio** → the **Investments (broker)** balance (holdings + broker cash) for the **month selected in the Month tab**.

   A confirmation lists every change (old → new) first.
4. Check the cards: savings target hit? Savings rate? Over budget (red bars)? Emergency-fund months?

Overview averages only use months where you entered income or expenses; net-worth change only uses months with balances (missing values show `—`).

Sync saves to GitHub about 1.5 s after each edit (retrying when back online) and loads the latest data when the app opens or regains focus. If this device and GitHub both changed since the last sync, it asks which version to keep — it never overwrites silently.

## Where things live
| What | Where |
|---|---|
| App code (this repo, public, no data) | `index.html`, served by GitHub Pages from `main` |
| Your data (private) | `jm-kairos/money-data` → `money-data.json` |
| Token | Each browser's localStorage (`money.sync2`), **encrypted** with your passphrase; decrypted only in memory. Use **Disconnect this device** on shared computers. |

Note: all `jm-kairos.github.io/*` pages share one localStorage, which is why the token is encrypted. A custom domain would isolate it fully.

## For agents / developers
- **Standalone project.** It must not depend on, link to, share files or data with, or be referenced from any other project or app (owner's decision).
- A single self-contained file: inline CSS/JS, no dependencies, no inline event handlers, all user text escaped with `esc()`. Keep it lean: no frameworks, no build step.
- **CSP pins the inline script by SHA-256.** After *any* edit of the `<script>`, run `python csp_hash.py` (or the page won't run); `python csp_hash.py --check` verifies. `connect-src` allows `https://api.github.com` only; framing is blocked.
- Data model (`schema: 2`): `{schema, updated, settings:{incomes[], categories[{id,name,budget}], savings[{id,name,target}], accounts[{id,name,emergency}], emergencyMonths}, months:{"YYYY-MM":{income{}, expenses{}, saved{}, balances{}, note}}, fills:{key:[month, eur]}}`. Every load/restore/pull goes through `sanitize()` (ids, month keys, numbers, lengths); change the model only there.
- localStorage keys: `money.v1` (data), `money.meta` (`{sha, dirty}` for conflict detection), `money.sync2` (repo + encrypted token).
- Sync uses the GitHub Contents API: pull on load/focus, serialised debounced PUT with `sha`; a conflict (remote sha changed *and* local unsynced edits) asks the user; 409/422 → re-pull.
- **Tests:** `python -m http.server 8766` in this folder, open `http://127.0.0.1:8766/tests.html` — must show all passed. It runs the app's script in a sandbox (fake storage), so real data is never touched.
- **Never commit personal amounts** (this repo is public; the defaults are generic). Edit → `python csp_hash.py` → run tests → commit and push to `main` to deploy.
