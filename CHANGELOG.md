# Changelog — Shortsy Safe-Zone Reference Pack

All notable changes to the MIT-licensed Shortsy Safe-Zone Reference Pack are documented in this file.

## [1.2.0] — 2026-12-08
### Added
- **Explicit `organic` vs `ad` (Sponsored CTA `+4.5%` / `+86 px` bottom margin) presets** in `safe-zones.json` (`variants` + per-platform `presets.organic` and `presets.ad`), matching Shortsy's interactive Safe-Zone Checker engine (`bottomPct = min(44.0, organicBottomPct + 4.5)`).
- **4 dedicated Sponsored Ad `1080×1920` overlays (SVG + transparent PNG):**
  - `cross-platform-universal-ad-1080x1920-safe-zone.svg` / `.png` (`852×974 px`, bottom exclusion `706 px`)
  - `youtube-shorts-ad-1080x1920-safe-zone.svg` / `.png` (`852×974 px`, bottom exclusion `706 px`)
  - `instagram-reels-ad-1080x1920-safe-zone.svg` / `.png` (`882×1064 px`, bottom exclusion `646 px`)
  - `tiktok-ad-1080x1920-safe-zone.svg` / `.png` (`872×1034 px`, bottom exclusion `666 px`)
- **Zero-dependency mathematical & pixel validation script** (`scripts/validate_safe_zones.py`) verifying JSON geometry, universal intersection invariants, SVG `<rect>` bounds, and decoded RGBA PNG alpha channels across all 8 SVG/PNG pairs.
- **Remotion React `<SafeZoneGuide />` overlay component** and expanded **FFmpeg `drawbox`/overlay** snippets (both `organic` and `ad`) in `README.md`, plus the `v1.2.0` GitHub publication and release checklist.

### Fixed
- Re-rendered all 8 transparent PNGs (`4` organic + `4` ad) directly from the `v1.2.0` SVGs so footer version strings (`v1.2.0`), right-rail label placement, and pixel alpha boundaries match `safe-zones.json` 1:1 (fixing stale `v1.0.0` PNG footers left over from `v1.1.0`).

## [1.1.0] — 2026-12-08
### Added
- **Cross-Platform Universal overlay** (`cross-platform-universal-1080x1920-safe-zone.png` & `.svg`) showing the `852×1060 px` universal safe box (`x: 48–900, y: 240–1300`) intersecting YouTube Shorts, Instagram Reels, and TikTok with visual reference edges for each platform.
- **`cross-platform-universal` schema entry** and file references in `safe-zones.json` (`version: "1.1.0"`).
- **One-click downloadable bundle** `shortsy-safe-zone-pack-v1.1.0.zip` packaging all 4 PNGs, 4 SVGs, `safe-zones.json`, `README.md`, `METHODOLOGY.md`, `CHANGELOG.md`, and `LICENSE`.
- **NLE & compositor import guides** in `README.md` for **Adobe Premiere Pro**, **Adobe After Effects** (Guide Layer workflow), **DaVinci Resolve**, **CapCut Desktop**, and **Final Cut Pro**, plus explicit device/OS/A-B UI variance limitations.

### Fixed
- Aligned `<title>` and footer version metadata across all three individual platform SVGs (`youtube-shorts`, `instagram-reels`, `tiktok`) from `v1.0.0` to `v1.1.0`.

## [1.0.0] — 2026-11-24
### Added
- Initial MIT-licensed release of `1080×1920` (9:16) transparent PNG & SVG safe-zone overlays for YouTube Shorts, Instagram Reels, and TikTok.
- Machine-readable `safe-zones.json` specification with pixel and percentage margins plus observed device viewport ranges.
- `METHODOLOGY.md` documenting mobile viewport variance, OS scaling, and non-guarantee disclaimers.
