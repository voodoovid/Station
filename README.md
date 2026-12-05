# Station

The Amankenzie Station weather app, as one app that works at home and away.
This repo holds only the app's code: no weather data, addresses, coordinates or tokens.
At home it reads the Mac mini live over its secure address; away it reads the online copy
kept in a private repo, using a read-only token stored only on each device.

- `index.html`: the Station app (v1.37). Add it to the Home Screen from Safari.
  - Live from the Mac mini when its secure address answers (checked in under 2 s at start, then every minute).
  - Switches to the online copy by itself when the Mac mini can't be reached (for example on cellular), and back again at home.
  - A notice at the top shows whenever it is on the online copy (how old it is, and that it is read-only).
  - Settings › Data source: **Always use the online copy** switch, Mac mini address, GitHub token (Show, Copy token, Remove token, which asks first).
  - Updates itself: on opening it checks GitHub for a newer version (skipping caches) and reloads.
  - Needs Station server v1.20 or newer on the Mac mini.
  - v1.26 (signposts): a Details button on every chart and on the History test, named Station / Guide / Settings buttons, Settings on both pages, Why on the Best source rows.
  - v1.27 (one menu) added a Station menu in front of the tabs; it was removed again in v1.28.
  - v1.28 (regrouped by question): the Station button opens the same window on both pages, with five tabs: My forecast (Against others, Hour by hour, Learning test), Best source (ranking, plus Tempest against Environment Canada), Rain check, Records, and System (connections, every forecast-saving light once, battery, Settings). The gear opens System at Settings.
  - v1.29 (calmer screens): every Station tab and every chart details window opens with a one-line verdict; one range for Station History and its chart details and one for the whole Station window (every tab and the score details follow it), both remembered between visits; explanations are folded behind About this.
  - v1.30: larger text throughout the chart details windows; every verdict line is green unless there is an issue, then red (chart details turn red for a stale reading, freezing, gusts of 60 km/h or more, heavy rain, pressure falling 3 hPa in 3 hours, UV 8 or more, or lightning within 10 km in the last hour).
  - v1.31 (guide): the Guide button opens the guide at the part for the screen you are on, highlighted; the Station window and the chart details windows have their own Guide button; a Records tab entry; the Learning test banner matches the other verdict lines.
  - v1.32 (hours ahead): on My forecast › Against others, an Hours ahead slider (two handles, plus 1–3, 4–6 and All) above the Temperature and the Feels-like cards picks which of the 1 to 6 hours ahead decide the winner. The Best badges, the verdict line, View data and the Miss by hours ahead chart (other hours fade) follow it; each section remembers its choice. Worked out in the app from the per-hour scores, so the Mac mini server is unchanged.
  - v1.33: a feels-like verdict line ("… is the closest on feels-like") under the temperature one at the top of Against others; it follows the Feels-like slider.
  - v1.34: the feels-like verdict line moved down to sit just above the Feels-like section, so it stays in view next to its slider.
  - v1.35: an Hours ahead slider on Best source (1–24 h, quick 1–3, 4–6, 1–6, All); the verdict, ranking, Why and day-by-day table follow it and it is remembered. Needs Mac mini server v1.21 (per-hour totals); with an older server the tab works as before and says so.
  - v1.36 (corrected rain): with Mac mini server v1.22, Station's rain (charts, records, totals) is Tempest online's corrected figure minute by minute, with the hub reading ÷ its gauge-test over-read (about 1.27) for minutes not online yet. The Rain check tab keeps the hub's own readings, now labelled Station raw, and its verdict and the System tab row turn green while the correction is working. With an older server it behaves as before.
  - v1.37 (audit): hover hints now show on every tap target, not only buttons: the connection test link and the score cards too.
- `test.html`: green/red Station Test (v0.1), proves both sources.
- `tools/`: how `index.html` is made from the Station page (`build_app.py`, `station_link.js`; the build also applies the v1.25, v1.26, v1.28, v1.29, v1.30, v1.31, v1.32, v1.33, v1.34, v1.35, v1.36 and v1.37 app-only changes) and its browser tests (`test_app.py`: sources and windows; `test_walk.py`: every tab, verdicts, About this and the remembered ranges; `test_guide.py`: the guide from every screen).

Versions in this repo: Station Test v0.1, Station app v1.21, v1.22, v1.23, v1.24, v1.25, v1.26, v1.27, v1.28, v1.29, v1.30, v1.31, v1.32, v1.33, v1.34, v1.35, v1.36, v1.37 (17 app versions).
The user-friendliness plan (v1.26 to v1.31) is complete.
Restore point: branch `restore-v1.25` is the app exactly as it was before the user-friendliness rework began.
