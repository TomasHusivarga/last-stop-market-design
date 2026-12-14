# Presentation Asset Provenance

## Current design-source revision

The editable sources reflect D-041–D-050, contract revision 1.7. D-044 requires the installed Stock Runner and positive configured par; it transfers owned stock only and never orders stock. D-045 assigns Coastal Squall's two-tick delay per exposed cell to weather-rush, with Coastal Cover removing one tick globally and a covered walkway removing one additional tick only under its footprint. The editable files are `GAME_PRESENTATION.html`, both SVG builders, and `tools/build_standalone_presentation.py`. Running the SVG builders refreshes concept assets under this folder's `outputs/`; the packaging tool embeds those images in the standalone HTML.

The current HTML gallery references `outputs/gameplay/05_stock_runner.svg`, `outputs/gameplay/07_coastal_service_charter.svg`, and `outputs/gameplay/08_progression_sheet.svg`; the two builders also define a Charter scene in the system/UI set. The intended current gallery includes the active-cycle settlement schematic, a five-slot Charter scene showing the fixed Focus rotation and all five terminals operating in every slot (one Focus, four Automated, no Standby), and the progression sheet showing the campaign network, functional expansion stages, and Charter. The partner HTML also explains reinvestment as an available choice whose earning effect remains unmeasured, and gives the exact Charter medal thresholds. The immutable attempt rules are: each attempt has exactly five result slots; an interruption before slot commit retries the same slot seed and IDs without settlement; a committed result, even a poor one, is final within that attempt. Trying again starts a fresh five-slot attempt and preserves prior settled Credits, assets, claims, and attempt summary. Scores are computed independently for each attempt from stable people in party manifests with immutable party membership, pooled across that attempt's 25 terminal-cycle results and per terminal's five results. Each attempt earns its highest qualifying medal; the best completed medal is stored separately, with no score pooling across attempts.

The Charter scenes depict rotating focus across all five terminals, with four automated terminals and no Standby; the images do not explain the complete retry and scoring lifecycle. Builders at `tools/build_mockups.py` and `tools/build_gameplay_mockups.py` write twelve system/UI concepts and nine gameplay-shaped scene concepts under `outputs/`; `tools/build_standalone_presentation.py` writes `outputs/GAME_PRESENTATION_STANDALONE.html`. Their backdrop PNGs remain in `GameSheet/outputs/presentation/`, and the SVG builders embed their image data. The generation date below refers to the source concept art, not this presentation rebuild.

## Visual QA record

- **Current result:** Refreshed presentation outputs passed structural checks: all 21 SVGs parse; 20 contain embedded base64 raster images and the progression sheet is vector-only. The standalone HTML has four embedded `data:image/*` sources and no relative image references. Required D-045 Coastal Squall, Automated/No Standby Charter, and 12x8/14x8/16x8 progression text is present, and stale “Complete simulator integration and calibration” copy is absent.
- **Visual review evidence:** The standalone HTML was rendered with local headless Edge to `GameSheet/outputs/presentation-review/standalone-final.png` (about 2.97 MB) and visually inspected. This review image is rendered evidence, distinct from the generated SVG and HTML source outputs. It does not validate simulator/runtime behavior or player response.
- **Scope:** These checks do not demonstrate the complete immutable retry and score lifecycle visually. Runtime/player validation has not been performed.

## Generation record

- **Generated:** 2026-12-12
- **Service:** OpenAI hosted image-generation tool exposed as `image_gen` in Codex
- **Exact model/version:** Not exposed by the tool interface
- **Use:** Concept art for a partner review; none of these images is a runtime capture or approved game asset
- **Reference chain:** The low-poly, graphic/isometric and clay variants were restyled from the recommended terminal scene. The six-panel study used that same scene as its composition reference. The twelve system/UI concepts and nine gameplay scene mockups use the generated Tinbell concept image as a subdued scene plate, with authored vector UI, terminal maps, fixture placements, upgrade states, progression, and campaign values drawn from the current GameSheet data.
- **Prompt instruction:** Each generated image prompt included: “Remove the AI-generated look from this image so it looks natural — for a photographic image, like it was taken with an iPhone 12 camera.” Each prompt also explicitly retained the requested stylized 3D concept treatment.

## Files

| File | Prompt / treatment |
|---|---|
| `terminal-style-recommended.png` | Warm handcrafted miniature ferry hall, weathered timber, soft coastal light |
| `terminal-style-low-poly.png` | Same scene restyled with simplified geometry and matte painted surfaces |
| `terminal-style-graphic-isometric.png` | Same scene restyled with crisp graphic forms, a restrained palette and simplified surfaces |
| `terminal-style-clay-miniature.png` | Same scene restyled as a tactile stop-motion clay miniature |
| `six-stage-environment-study.png` | Six-panel environment dressing study; same room and gameplay, decorative treatment evolves |
| `tinbell-terminal.png` | Handcrafted 2.5D Tinbell terminal scene plate used beneath vector concept screens |
| `mockups/01_arrival_brief.svg`–`mockups/12_next_plan.svg` | Twelve system/UI concept screens covering first route, planning, live shift, settlement, automation, stock, weather, dual gates, Coastal Service Charter, challenges, and bounded free play; values are design illustrations, not simulated outcomes |
| `gameplay/01_first_shift.svg`–`gameplay/09_queue_marshal_pivot.svg` | Nine gameplay-shaped scene composites built by `tools/build_gameplay_mockups.py` from existing Tinbell concept art and the six-stage environment study; authored overlays are aligned to current design data but are not runtime captures or simulation results |

The five generated concept PNGs stay in `GameSheet/outputs/presentation/` and are preserved as source artwork. SVG screen mockups and the standalone HTML are written under `17_Game_Presentation/outputs/`; the builders produce twelve system/UI concepts and nine gameplay-shaped scene concepts. The standalone file is `outputs/GAME_PRESENTATION_STANDALONE.html` and contains embedded imagery. The separate visual-review render is `GameSheet/outputs/presentation-review/standalone-final.png`; it is not a generated source asset or runtime capture.

## Terms reference

The OpenAI [Europe Terms of Use](https://openai.com/policies/terms-of-use/) page was checked on 2026-12-12. It states that, as between the user and OpenAI and to the extent permitted by applicable law, the user owns Output; it also notes that service-specific or business terms can apply and that outputs may not be unique. The image tool did not expose the account plan or model version. This reference is retained for review; it is not legal advice, copyright clearance, or an approval for production use.

Before a production asset decision, verify the terms applicable to the account and service at that time. Keep these images parked as presentation concepts until a production use is requested and reviewed.

The achievement-unlock chime is a planned audio asset only. It has not been generated, recorded, mixed, or validated.
