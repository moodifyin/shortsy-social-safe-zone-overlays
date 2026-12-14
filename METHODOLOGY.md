# Safe-Zone Measurement Methodology (`v1.2.0`)

## Canvas & Coordinate System
- **Reference canvas:** `1080 × 1920 px` (standard 9:16 Full HD vertical master).
- **Origin:** `(0, 0)` at top-left; `x` increases rightward (`0..1080`), `y` increases downward (`0..1920`).
- **Percentages:** `top` and `bottom` exclusions are expressed as percentages of `1920 px`; `left` and `right` exclusions are expressed as percentages of `1080 px`.

## Practical Envelope vs. Single-Device Pixel Capture
Mobile short-form players do not render identical chrome across every phone. Three variables shift UI overlays on the exact same `1080×1920` export:

1. **Device Aspect Ratio:** Modern smartphones span `16:9` (`1.78`), `19.5:9` (`2.17`, iPhone 14/15/16 class), and `20:9` (`2.22`, modern Android flagships). Taller screens crop left/right edges slightly when scaling to fill, while shorter screens push bottom metadata higher onto the frame.
2. **OS & Accessibility Scaling:** Dynamic Type (iOS), Android display/font scaling, notch/Dynamic Island cutouts, and gesture navigation bars alter top status clearance and bottom caption height.
3. **Platform A/B UI Experiments & Caption State:** YouTube Shorts, Instagram Reels, and TikTok continuously test extra pills (shopping tags, topic chips, remix buttons, related-video buttons, and expanded descriptions).

Because of this variance, each overlay encodes a **conservative practical reference margin** rather than a single device screenshot's tightest pixel edge:

### Organic Presets (`variant = "organic"`)

| Platform | Top Margin | Bottom Margin | Left Bleed | Right Rail | Organic Safe Box (`w × h`) | Observed Typical Range |
| --- | --- | --- | --- | --- | --- | --- |
| YouTube Shorts | `240 px` (`12.50%`) | `620 px` (`32.29%`) | `48 px` (`4.44%`) | `180 px` (`16.67%`) | `852 × 1060 px` (`x: 48..900, y: 240..1300`) | Top `190–288`, Bottom `576–672`, Right `130–192` |
| Instagram Reels | `210 px` (`10.94%`) | `560 px` (`29.17%`) | `48 px` (`4.44%`) | `150 px` (`13.89%`) | `882 × 1150 px` (`x: 48..930, y: 210..1360`) | Top `190–230`, Bottom `420–620`, Right `130–160` |
| TikTok | `220 px` (`11.46%`) | `580 px` (`30.21%`) | `48 px` (`4.44%`) | `160 px` (`14.81%`) | `872 × 1120 px` (`x: 48..920, y: 220..1340`) | Top `160–240`, Bottom `480–640`, Right `140–170` |
| Cross-Platform Universal | `240 px` (`12.50%`) | `620 px` (`32.29%`) | `48 px` (`4.44%`) | `180 px` (`16.67%`) | `852 × 1060 px` (`x: 48..900, y: 240..1300`) | Intersection of Shorts ∩ Reels ∩ TikTok |

### Sponsored / Paid Ad Presets (`variant = "ad"`)

Paid and boosted short-form placements inject a persistent **Sponsored CTA button banner** directly above the organic channel handle and caption stack. To stay synchronized with Shortsy's interactive safe-zone engine (`bottomPct = min(44.0, organicBottomPct + 4.5)`):

- **Added Bottom Clearance:** `+4.5%` of `1920 px` = **`+86 px`** (`round(1920 × 0.045) = 86`), capped at `44.0%` (`845 px`) max bottom exclusion.
- **Exact Ad Preset Coordinates (`1080 × 1920`):**

| Platform (`Ad` Preset) | Top Margin | Bottom Margin (`Organic + 86 px`) | Left Bleed | Right Rail | Ad Safe Box (`w × h`) |
| --- | --- | --- | --- | --- | --- |
| YouTube Shorts (Ad) | `240 px` (`12.50%`) | `706 px` (`36.77%`, formula `36.79%`) | `48 px` (`4.44%`) | `180 px` (`16.67%`) | `852 × 974 px` (`x: 48..900, y: 240..1214`) |
| Instagram Reels (Ad) | `210 px` (`10.94%`) | `646 px` (`33.65%`, formula `33.67%`) | `48 px` (`4.44%`) | `150 px` (`13.89%`) | `882 × 1064 px` (`x: 48..930, y: 210..1274`) |
| TikTok (Ad) | `220 px` (`11.46%`) | `666 px` (`34.69%`, formula `34.71%`) | `48 px` (`4.44%`) | `160 px` (`14.81%`) | `872 × 1034 px` (`x: 48..920, y: 220..1254`) |
| Cross-Platform Universal (Ad) | `240 px` (`12.50%`) | `706 px` (`36.77%`, formula `36.79%`) | `48 px` (`4.44%`) | `180 px` (`16.67%`) | `852 × 974 px` (`x: 48..900, y: 240..1214`) |

## Cross-Platform Intersection Rule
If you publish one master vertical export across YouTube Shorts, Instagram Reels, and TikTok without re-rendering captions per platform:
- **Organic posts:** Keep all burned-in subtitles and opening title cards inside `x: 48..900 px` (`852 px` wide) and `y: 240..1300 px` (`1060 px` tall). For talking-head subtitles specifically, anchoring two-line captions horizontally within `x: 60..900` and vertically between `y: 960` and `y: 1260` keeps them clear of lower descriptions while staying below the speaker's chin.
- **Sponsored / Paid Ads:** Raise the bottom caption ceiling by `86 px` so text never sits below `y: 1214 px` (recommended subtitle anchor band `y: 900..1180 px`).

## Automated Verification
Run `python scripts/validate_safe_zones.py` after any coordinate, SVG, or PNG edit to confirm:
1. Exact arithmetic invariants (`x = left`, `y = top`, `x2 = 1080 - right`, `y2 = 1920 - bottom`) for both `organic` and `ad` presets.
2. Exact pixel-to-percentage parity (`<= 0.01%`) and universal intersection invariance across Shorts, Reels, and TikTok.
3. Exact `1080×1920` 8-bit RGBA PNG geometry, transparent safe interiors (`alpha = 0`), and SVG `<rect>` alignment across all 8 overlays.

## Non-Guarantee Notice
These coordinates and overlays are practical reference guides maintained by [Shortsy](https://shortsyflow.com). Always spot-check critical ad graphics, sponsor lower-thirds, or legal disclaimers in each platform's native mobile upload and ad previewer before publishing.
