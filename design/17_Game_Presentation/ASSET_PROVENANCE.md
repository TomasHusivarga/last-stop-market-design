# Presentation Asset Provenance

## Current design and decision status

The presentation reflects D-041–D-051 and contract revision 1.8. The mechanics baseline is selected; the visual setting is pending partner review. Resonant Biome is the author recommendation for that discussion, with Listening Garden and Night Signal Cooperative shortlisted as alternatives. No setting is partner-approved, production-locked, player-tested, or runtime-validated.

D-044 requires the installed Stock Runner and positive configured par; it transfers owned stock only and never orders stock. D-045 assigns Coastal Squall's two-tick delay per exposed cell to weather-rush, with Coastal Cover removing one tick globally and a covered walkway removing one additional tick only under its footprint. The new generated images are environment concepts only. They do not accurately show 12×8→14×8→16×8, +16 legal cells and one fixture-slot pair per purchased expansion, or full Charter status and results. The partner HTML pairs them with authored `outputs/gameplay/08_progression_sheet.svg` and `outputs/gameplay/07_coastal_service_charter.svg` for the common mechanics illustrations.

## Creative direction image record

- **Generated:** 2026-12-14, based on the source image file timestamps.
- **Service:** OpenAI hosted image-generation tool exposed as `image_gen` in Codex.
- **Exact model/version:** Not exposed by the tool interface.
- **Use:** Six exploratory environment setting concepts and nine early/midgame/Charter environment studies for partner review. They are not gameplay captures, exact fixture/layout references, production-approved assets, or evidence of player preference.
- **Terms reference:** The OpenAI [Europe Terms of Use](https://openai.com/policies/eu-terms-of-use/) was checked on 2026-12-14. Its output-ownership language applies subject to applicable law and potentially other service/business terms; it also notes outputs may not be unique. This is a retained reference, not legal advice or a clearance decision. Recheck terms applicable to the account and service before production use.
- **Prompt record:** The six concepts use a shared early-operation composition with the fictional setting varied; the nine follow-up studies carry the shortlisted settings through early, midgame, and Charter scenes. All prompt variants included: “Remove the AI-generated look from this image so it looks natural — for a photographic image, like it was taken with an iPhone 12 camera.” They also clarified that, for these stylized concepts, “natural” means plausible material response and coherent lighting while preserving the concept-art style. This summary is not a verbatim per-image prompt log.
- **Delivery conversion:** The original PNGs remain under `GameSheet/outputs/creative-direction/`. Partner-facing HTML references the matching JPEG derivatives under `GameSheet/outputs/creative-direction/web/`; these were converted from PNG to JPEG at quality 88 to reduce standalone page size. Source PNGs remain intact. Do not copy the originals into the public mirror for this gallery.

| Setting | Source concept | Web derivative |
|---|---|---|
| Listening Garden | `outputs/creative-direction/01-listening-garden.png` | `outputs/creative-direction/web/01-listening-garden.jpg` |
| Folded Archive | `outputs/creative-direction/02-folded-archive.png` | `outputs/creative-direction/web/02-folded-archive.jpg` |
| Night Signal Cooperative | `outputs/creative-direction/03-night-signal-cooperative.png` | `outputs/creative-direction/web/03-night-signal-cooperative.jpg` |
| Cloudline Relay | `outputs/creative-direction/04-cloudline-relay.png` | `outputs/creative-direction/web/04-cloudline-relay.jpg` |
| Glasshouse Districts | `outputs/creative-direction/05-glasshouse-districts.png` | `outputs/creative-direction/web/05-glasshouse-districts.jpg` |
| Resonant Biome | `outputs/creative-direction/06-resonant-biome.png` | `outputs/creative-direction/web/06-resonant-biome.jpg` |

| Setting | Stage image derivatives |
|---|---|
| Listening Garden | `outputs/creative-direction/web/progression-listening-garden-early.jpg`, `outputs/creative-direction/web/progression-listening-garden-mid.jpg`, `outputs/creative-direction/web/progression-listening-garden-charter.jpg` |
| Resonant Biome | `outputs/creative-direction/web/progression-resonant-biome-early.jpg`, `outputs/creative-direction/web/progression-resonant-biome-mid.jpg`, `outputs/creative-direction/web/progression-resonant-biome-charter.jpg` |
| Night Signal Cooperative | `outputs/creative-direction/web/progression-night-signal-early.jpg`, `outputs/creative-direction/web/progression-night-signal-mid.jpg`, `outputs/creative-direction/web/progression-night-signal-charter.jpg` |

The nine stage source PNGs with the same base names are retained beside the six source concepts in `outputs/creative-direction/`; the JPEG derivatives are in `outputs/creative-direction/web/`. All creative-direction raster references in the partner HTML use the derivatives.

## Prior concept art and mockups

Older harbor-style concept art remains in `GameSheet/outputs/presentation/` as a legacy visual comparator, not a selected direction. `outputs/gameplay/05_stock_runner.svg` illustrates active-cycle settlement; `outputs/gameplay/07_coastal_service_charter.svg` and `outputs/gameplay/08_progression_sheet.svg` are the current authored diagrams paired with the environmental concepts. These SVGs are design mockups, not runtime captures. Other system/UI and gameplay SVGs are generated by `tools/build_mockups.py` and `tools/build_gameplay_mockups.py`; authored SVG overlays can reflect design data, but do not prove implementation behavior.

The standalone packaging tool is `tools/build_standalone_presentation.py`; it embeds all HTML `<img>` assets as data URIs in `outputs/GAME_PRESENTATION_STANDALONE.html`. The images and packaging step provide no evidence of audio, player comprehension, gameplay, runtime parity, performance, balance, production feasibility, or market demand. No audio asset is generated, recorded, mixed, or validated.
