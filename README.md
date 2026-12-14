# Shortsy Safe-Zone Reference Pack (v1.2.0)

Transparent 1080x1920 (9:16) PNG and SVG safe-zone overlays plus machine-readable JSON bounds for YouTube Shorts, Instagram Reels, TikTok, and a combined Cross-Platform Universal overlay (`852x1060 px` organic, `852x974 px` sponsored ad).

Drop any PNG onto the top video track in Adobe Premiere Pro, Adobe After Effects, DaVinci Resolve, CapCut Desktop, or Final Cut Pro to keep captions, opening hooks, lower thirds, and speaker faces clear of mobile app overlays. Automated pipelines can read [`safe-zones.json`](./safe-zones.json) directly for FFmpeg or Remotion renders.

> Reference guide notice: Platform UI varies by device aspect ratio (`16:9`, `19.5:9`, `20:9`), OS version (iOS and Android), system font scaling, expanded caption state, and active platform UI experiments. Treat these overlays as practical reference guides. Actual pixel boundaries vary across devices.

## Included files (organic and sponsored ad presets)

Download the complete bundle from [`shortsy-safe-zone-pack-v1.2.0.zip`](./shortsy-safe-zone-pack-v1.2.0.zip) or on the [2026 YouTube Shorts, Reels, and TikTok Safe-Zone Guide](https://shortsyflow.com/guides/youtube-shorts-safe-zones-2026), or pick individual `1080x1920` overlays below.

### Organic presets (`variant = "organic"`)

| Platform | Transparent PNG (`1080x1920`) | Vector SVG (`1080x1920`) | Safe Box (`x, y, w x h`) |
| --- | --- | --- | --- |
| Cross-Platform Universal | [`cross-platform-universal-1080x1920-safe-zone.png`](./cross-platform-universal-1080x1920-safe-zone.png) | [`cross-platform-universal-1080x1920-safe-zone.svg`](./cross-platform-universal-1080x1920-safe-zone.svg) | `x=48, y=240, 852x1060 px` (Shorts, Reels, and TikTok intersection) |
| YouTube Shorts | [`youtube-shorts-1080x1920-safe-zone.png`](./youtube-shorts-1080x1920-safe-zone.png) | [`youtube-shorts-1080x1920-safe-zone.svg`](./youtube-shorts-1080x1920-safe-zone.svg) | `x=48, y=240, 852x1060 px` |
| Instagram Reels | [`instagram-reels-1080x1920-safe-zone.png`](./instagram-reels-1080x1920-safe-zone.png) | [`instagram-reels-1080x1920-safe-zone.svg`](./instagram-reels-1080x1920-safe-zone.svg) | `x=48, y=210, 882x1150 px` |
| TikTok | [`tiktok-1080x1920-safe-zone.png`](./tiktok-1080x1920-safe-zone.png) | [`tiktok-1080x1920-safe-zone.svg`](./tiktok-1080x1920-safe-zone.svg) | `x=48, y=220, 872x1120 px` |

### Sponsored ad presets (`variant = "ad"`, `+4.5%` / `+86 px` bottom CTA margin)

Paid vertical ads display a persistent Sponsored CTA button bar directly above the organic channel handle and caption block (`bottomPct = min(44.0, organicBottomPct + 4.5)`, adding `86 px` on a `1920 px` frame):

| Platform (`Ad` Preset) | Transparent PNG (`1080x1920`) | Vector SVG (`1080x1920`) | Ad Safe Box (`x, y, w x h`) |
| --- | --- | --- | --- |
| Cross-Platform Universal (Ad) | [`cross-platform-universal-ad-1080x1920-safe-zone.png`](./cross-platform-universal-ad-1080x1920-safe-zone.png) | [`cross-platform-universal-ad-1080x1920-safe-zone.svg`](./cross-platform-universal-ad-1080x1920-safe-zone.svg) | `x=48, y=240, 852x974 px` (bottom `706 px`) |
| YouTube Shorts (Ad) | [`youtube-shorts-ad-1080x1920-safe-zone.png`](./youtube-shorts-ad-1080x1920-safe-zone.png) | [`youtube-shorts-ad-1080x1920-safe-zone.svg`](./youtube-shorts-ad-1080x1920-safe-zone.svg) | `x=48, y=240, 852x974 px` (bottom `706 px`) |
| Instagram Reels (Ad) | [`instagram-reels-ad-1080x1920-safe-zone.png`](./instagram-reels-ad-1080x1920-safe-zone.png) | [`instagram-reels-ad-1080x1920-safe-zone.svg`](./instagram-reels-ad-1080x1920-safe-zone.svg) | `x=48, y=210, 882x1064 px` (bottom `646 px`) |
| TikTok (Ad) | [`tiktok-ad-1080x1920-safe-zone.png`](./tiktok-ad-1080x1920-safe-zone.png) | [`tiktok-ad-1080x1920-safe-zone.svg`](./tiktok-ad-1080x1920-safe-zone.svg) | `x=48, y=220, 872x1034 px` (bottom `666 px`) |

Machine-readable specification and automated check:
- [`safe-zones.json`](./safe-zones.json) (`version: "1.2.0"`, backwards-compatible root organic keys plus `presets.organic` and `presets.ad`)
- [`scripts/validate_safe_zones.py`](./scripts/validate_safe_zones.py) (zero-dependency Python stdlib check across JSON, SVGs, and PNG alpha pixels)

## NLE and compositor import instructions

Create a `1080x1920` (`9:16`) timeline or composition first, align captions, titles, and speaker faces inside the dashed green safe box, and hide, disable, or mark the overlay as a Guide Layer before final export.

### Adobe Premiere Pro
1. Open Sequence > Sequence Settings and verify Frame Size is `1080` horizontal by `1920` vertical (`9:16`).
2. Import your chosen `.png` overlay (`Ctrl/Cmd + I`) and drag it onto the highest video track (such as `V4`), stretching it across the full sequence duration.
3. Optional: right-click the track header and choose Lock Track so you do not nudge the guide while positioning Essential Graphics captions.
4. Before exporting (`Ctrl/Cmd + M`), click the Toggle Track Output (eye icon) on the overlay track to hide it, or right-click the clip and uncheck Enable.

### Adobe After Effects
1. Create or open a `1080x1920` (`9:16`, square pixels) composition via Composition > Composition Settings (`Ctrl/Cmd + K`).
2. Import your chosen `.png` overlay (`Ctrl/Cmd + I`) and place it at Layer 1 (top of the layer stack), confirming Transform Scale is `100%, 100%` and Position is `540, 960`.
3. Right-click the overlay layer and select Guide Layer (a blue grid icon appears next to the layer name), then click the Lock toggle.
4. Both the Render Queue and Adobe Media Encoder omit Guide Layers automatically unless overridden in Render Settings, preventing accidental burn-in.

### DaVinci Resolve
1. Open File > Project Settings > Master Settings and set Timeline Resolution to `1080 x 1920` (or check Use vertical resolution).
2. Drag the `.png` overlay into the Media Pool and drop it onto your topmost video track (`V3` or `V4`) in the Edit page.
3. Verify in Inspector > Transform that Zoom is `1.000` and Position is `0, 0`, then lock the track with the padlock icon.
4. Before rendering on the Deliver page, disable the overlay track header (or select the PNG clip and press `D`) so the guide is excluded from export.

### CapCut Desktop
1. Click Ratio beneath the preview player and select `9:16` (exports at `1080p` as `1080x1920`).
2. Click Import, select the `.png` overlay, and drag it onto the topmost overlay track above your video and text layers, extending its duration to match the timeline.
3. Check Video > Basic > Scale is `100%` and Position is `X: 0, Y: 0`, then click the Lock icon on the overlay track while aligning captions inside the green safe box.
4. Before clicking Export, click Hide Track (eye icon) on the guide track (or delete the guide clip) so it does not burn into the finished MP4.

### Final Cut Pro
1. Create a New Project (`Cmd + N`), set Video Format to Vertical and Resolution to `1080 x 1920`.
2. Import the `.png` overlay (`Cmd + I`) and connect it as a Connected Clip above your primary storyline and title layers (`Q`), extending it to the end of the project.
3. Confirm in the Video Inspector that Spatial Conform is set to Fit (or None at `100%` scale) so it aligns `1:1` with the `1080x1920` frame.
4. Before File > Share, select the overlay clip and press `V` to disable it so it is omitted from the exported file.

## Programmatic pipelines (`safe-zones.json`)

```js
import spec from "./safe-zones.json";

const organicBox = spec.platforms["cross-platform-universal"].presets.organic.safe_box_px;
// { x: 48, y: 240, x2: 900, y2: 1300, width: 852, height: 1060 }

const adBox = spec.platforms["cross-platform-universal"].presets.ad.safe_box_px;
// { x: 48, y: 240, x2: 900, y2: 1214, width: 852, height: 974 }
```

### FFmpeg preview QA (`overlay` and `drawbox`, tested on FFmpeg 2025-03-31)

Run these commands only on QA preview files (`preview_*.mp4`). Never keep the guide overlay in final production renders:

```bash
# 1. Composite transparent PNG guide (organic) over a 1080x1920 vertical clip
ffmpeg -i input_9x16.mp4 -i cross-platform-universal-1080x1920-safe-zone.png \
  -filter_complex "[0:v][1:v]overlay=0:0" -c:a copy preview_safe_zone.mp4

# 2. Draw exact Universal Organic safe box (x=48, y=240, w=852, h=1060) directly
ffmpeg -i input_9x16.mp4 \
  -vf "drawbox=x=48:y=240:w=852:h=1060:color=0x10b981@0.85:t=4" \
  -c:a copy preview_drawbox_organic.mp4

# 3. Draw Universal Sponsored Ad safe box (852x974) + amber +86 px CTA danger zone
ffmpeg -i input_9x16.mp4 \
  -vf "drawbox=x=48:y=240:w=852:h=974:color=0x10b981@0.85:t=4,drawbox=x=0:y=1214:w=1080:h=86:color=0xf59e0b@0.35:t=fill" \
  -c:a copy preview_drawbox_ad.mp4
```

### Remotion React overlay component (`SafeZoneGuide.tsx`)

Drop `<SafeZoneGuide />` inside any `1080x1920` `<Composition>` during Remotion Studio preview (gated on `getRemotionEnvironment().isStudio` so guides never burn into `remotion render` outputs):

```tsx
import React from "react";
import { AbsoluteFill, getRemotionEnvironment } from "remotion";
import spec from "./safe-zones.json";

type PlatformKey = keyof typeof spec.platforms;
type VariantKey = "organic" | "ad";

export const SafeZoneGuide: React.FC<{
  platform?: PlatformKey;
  variant?: VariantKey;
  studioOnly?: boolean;
}> = ({ platform = "cross-platform-universal", variant = "organic", studioOnly = true }) => {
  if (studioOnly && !getRemotionEnvironment().isStudio) return null;

  const preset = spec.platforms[platform].presets[variant];
  const { exclusions_px: ex, safe_box_px: box } = preset;

  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: ex.top, background: "rgba(239,68,68,0.34)" }} />
      <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, height: ex.bottom, background: "rgba(239,68,68,0.34)" }} />
      <div style={{ position: "absolute", top: box.y, height: box.height, left: 0, width: ex.left, background: "rgba(239,68,68,0.22)" }} />
      <div style={{ position: "absolute", top: box.y, height: box.height, right: 0, width: ex.right, background: "rgba(239,68,68,0.34)" }} />
      <div
        style={{
          position: "absolute",
          left: box.x,
          top: box.y,
          width: box.width,
          height: box.height,
          border: "4px dashed #10B981",
          boxSizing: "border-box",
        }}
      />
    </AbsoluteFill>
  );
};
```

## Automated validation

Verify `safe-zones.json` invariants, SVG `viewBox` and `<rect>` alignment, and decoded RGBA PNG alpha boundaries using only Python's standard library:

```bash
python scripts/validate_safe_zones.py
```

## Device, OS, and platform UI limitations

- Viewport aspect ratio: Devices span `16:9` (`1.78`), `19.5:9` (`2.17`, modern iPhones), and `20:9` (`2.22`, modern Android flagships). Narrower or taller screens crop left and right edges when scaling to fill, while shorter screens push bottom captions higher onto the frame.
- OS and accessibility settings: iOS Dynamic Type, Android display and font scaling, punch-hole or Dynamic Island cutouts, and gesture navigation bars alter top and bottom clearance.
- Dynamic UI and A/B tests: Expanded multi-line descriptions, shopping or product anchors, related-video pills, topic chips, and remix buttons can extend exclusion zones beyond default collapsed presets.

## Live interactive browser preview

Preview your own video frame or clip locally in the browser (zero upload, no signup):
- Interactive checker: [Shorts Safe-Zone Checker](https://shortsyflow.com/tools/shorts-safe-zone-checker)
- Full 2026 spec and guide: [YouTube Shorts, Reels, and TikTok Safe Zones (2026)](https://shortsyflow.com/guides/youtube-shorts-safe-zones-2026)

## Methodology and versioning

- [`METHODOLOGY.md`](./METHODOLOGY.md) covers measurement assumptions, `organic` vs `ad` math, and non-guarantee notices.
- [`CHANGELOG.md`](./CHANGELOG.md) records release history (`v1.0.0` through `v1.2.0`).

## About Shortsy

Shortsy (https://shortsyflow.com) is an AI video clipping and creation platform. Its clipping engine, trained on thousands of viral Shorts and Reels, identifies compelling openings, preserves complete thoughts and filters repeated moments. Dynamic reframing follows speakers and visual context, while word-timed captions and high-quality exports prepare videos for publishing. Creative Studio also supports original animated videos and faceless channel workflows.

## License

MIT License. Copyright (c) 2026 Shortsy. See [`LICENSE`](./LICENSE). Free for commercial, open-source, agency, and creator workflows.
