# Deck structure

12–16 slides. No section dividers, no agenda slide, no per-creative ad cards. Each slide type below is a `type` in `deck.json`.

| # | Slide | `type` | What it shows |
|---|---|---|---|
| 1 | Cover | `cover` | Title, one-line scope (periods covered), meeting date. |
| 2 | Ringkasan · Pencapaian | `summary` | 4 win cards (big number, label, title, 2 lines of context) + optional red strip with the one thing that is truly bad. |
| 3+ | Per channel: Hasil | `results` | 3 stat tiles, a timeline table (metric, 3 periods left to right, "Artinya") or a chart, and an insight panel (chip, Apa artinya, Kenapa, Langkah berikutnya). |
| | Per channel: growth chart | `chart` | Full-width bar chart (e.g. regular revenue per day over 12 weeks) + a bar with "Artinya" and "Catatan". Use when a table hides a trend or a gap. |
| | Per channel: Kenapa | `why` | Cause chain diagram (see writing-rules). Only for the 1–2 channels where the "why" matters this week. |
| | Per channel: Per campaign | `campaign` | Full-width table, one row per campaign · ad set with a one-line definition under the name, the metrics, and a coloured decision (Tambah / Lanjut / Pantau / Hentikan / Nyalakan lagi). A bar underneath with Artinya + Langkah. |
| | Other work (website, tracking) | `results` with a chart | What changed and the first measurable effect. |
| | Lowest-priority channel last | any | e.g. offline store ads. |
| n-2 | Pelajaran · Yang berhasil | `lessons` | 4 cards: number, label, lesson, "Next: …". |
| n-1 | Top 5 prioritas | `priorities` | One table: priority (title + one-line detail), PIC, deadline, success measure. Only our side. |
| n | Keputusan rapat | `decisions` | 3 cards: the decision needed, what to do, what to watch. A note on which numbers are still running. |

Channel order: biggest revenue channel first, the channel being cut or least important last. Inside a channel: Hasil → (chart) → (Kenapa) → Per campaign.

The slide-number labels in the kicker pills ("05 · Shopify · Hasil") are filled in by the builder from the final order, so moving slides never breaks numbering.
