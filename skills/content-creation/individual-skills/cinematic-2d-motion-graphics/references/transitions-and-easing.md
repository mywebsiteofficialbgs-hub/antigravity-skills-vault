# Transitions & Easing Library

Always pick transitions that **motivate continuity** between adjacent scenes — something in the old shot leads directly into the new one.

| Transition | How It Works | Best Used When |
|---|---|---|
| **Blur-Cut** | Outgoing camera pushes in + defocuses (`sigma 0 -> 18 px`). Incoming scene starts at matching blur (`sigma 18 -> 0 px`) while pulling slightly back. | Shifting from wide context into a tight detail or visual metaphor. |
| **Circle / Aperture** | Circular mask anchored on a round element (lens, clock, seal, planet) expands to fill frame into Scene B, or closes onto next focal point. | Connecting two scenes sharing a circular geometry. |
| **Step-Back (Zero Cut)** | Camera zooms continuously outward with no cut at all, revealing the tiny hero object sits inside a vast environment (stadium, coast, parliament map, city). | Climax / expanding "not only X, but the entire Y". |
| **Page Lift** | Outgoing poster/card accelerates upward while a dark breathing poster enters beneath it. | Major sentence turn or contrast shift. |
| **Persistent Anchor ("Sun Stays")** | Geometric accent circle stays locked at exact same screen position while foreground subject swaps behind/under it. | Fast rhythmic comparison ("whether A or B"). |
| **Next Word Arrives First** | Incoming scene's oversized hero word sweeps across the outgoing scene before the incoming picture lands. | Voice-led editorial pacing; creates reading momentum. |
| **12-Frame Glitch (`0.2 s`)** | Brief sequence of hue flip, negative invert, desaturated grey frame + audio stutter/mute. | Deliberate world jump (stage → space, claim → shock reveal). |
| **Mosaic Wash Drain** | Tinted color wash breaks apart into shrinking pixel blocks to reveal the live stage below. | Opening frame hook (0.0–0.4 s). |
| **Photo Split Reveal** | Subject photo cracks along vertical center line; halves slide apart fast-out/slow-settle revealing a 3D object linked by 6 hairline radial threads. | Revealing the hidden mechanism/idea inside a photo. |

## Recommended Easing Curves
- **Entrance settle:** `ease_out_expo` or `ease_out_cubic` (fast start, long gentle landing — ~`0.45–0.55 s`).
- **Camera pan/zoom:** `smoothstep` or `ease_in_out_cubic` (zero sudden acceleration).
- **Split reveal halves:** `ease_out_quint` (explosive initial crack, graceful deceleration).
- **Typography fade:** `0.16–0.20 s` linear/cubic opacity + subtle blur-to-sharp (`6 px -> 0 px`).
- **Pixelate sharpen-in:** Block size `30 px -> 1 px` over `0.16 s` with micro `3 px` RGB split fading to `0`.
