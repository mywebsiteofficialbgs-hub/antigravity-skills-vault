# Editorial Typography Rules & Safe Zones

## 9:16 Vertical Safe Area (`1080 × 1920`)
- Horizontal safe margin: `72 px` left and right (`X: 72–1008 px`)
- Top UI clearance (status / Reels pills): `Y >= 180 px`
- Bottom UI clearance (captions, handle, buttons): `Y <= 1600 px`
- Hero word target height: `120–210 px` (`impact.ttf`, `ariblk.ttf`, `georgiab.ttf`)
- Quiet lead-in line: `46–68 px` (`seguisb.ttf`, `georgiai.ttf`, `bahnschrift.ttf`)
- Technical/editorial stamp: `20–28 px` uppercase tracked (`consola.ttf`)

## Verified Local Font Pairings (`C:\Windows\Fonts\`)
| Mood | Display | Lead / Body | Micro / Stamp |
|---|---|---|---|
| **Investigative Newspaper** | `georgiab.ttf` | `georgiai.ttf` / `seguisb.ttf` | `consola.ttf` |
| **Bold Editorial Poster** | `impact.ttf` | `bahnschrift.ttf` | `consolab.ttf` |
| **Modern Explainer** | `ariblk.ttf` | `seguisb.ttf` | `consola.ttf` |
| **Classic Historical** | `constanb.ttf` | `georgiai.ttf` | `consola.ttf` |
| **Hindi / Devanagari** | `NirmalaB.ttf` (HarfBuzz) | `Nirmala.ttf` (HarfBuzz) | `consola.ttf` |

## Readability & Polish Checks
- Always compute contrast via `pick_readable_text_color(bg_rgb)` — bright backgrounds get dark ink, dark backgrounds get bone/cream ink.
- Never let a highlighter swipe hide text — multiply/darken beneath ink OR draw translucent yellow/accent highlight **behind** dark text glyphs.
- Bookend opening & closing frames with matching graphic motifs (e.g., thin corner brackets `[ ]`, accent dot, masthead rule).
