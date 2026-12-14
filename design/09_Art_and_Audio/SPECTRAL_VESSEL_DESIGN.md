# Spectral Vessel Design

**Status:** Provisional production brief. The supplied reference establishes the art direction; vessel meshes, animation, audio, integration, and performance have not been produced or validated.

This document defines the visual family for the existing vessel assets. It does not change timetables, routes, passenger behavior, boarding rules, fares, or player controls. The supplied harbor reference at `Visual_References/00_Spectral_River_Harbor_Production_Reference.png` is the style anchor for a low-poly afterlife river harbor: dark timber and aged bronze, warm amber lantern light, restrained cyan spectral water, readable forms, and a mysterious but welcoming mood. Keep that internal image out of public mirror links. Historical Venetian gondola construction is a silhouette and craft reference only: use a long shallow hull and lifted ends as broad inspiration. Do not copy a particular gondola, ornament, photograph, diagram, or other protected design.

## Design contract

- Preserve the stable asset IDs `VESSEL_SKIF`, `VESSEL_COASTER`, and `VESSEL_FERRY`. They identify three cosmetic vessel classes; they do not add player ownership, purchase, assignment, route choice, retiming, or any passenger-capacity rule.
- Authored content remains authoritative for vessel identity when specified, and for every arrival, mooring, boarding, and departure event. The current [content database](../06_Progression_and_Content/content_database.json) owns terminal wave departure times and the `networkContracts` departure times. This brief adds no timetable fields. Do not infer a vessel ID from a terminal, act, visual size, or event time when content has not assigned one.
- Physical size, deck area, windows, seating, and visible passenger count are presentation only. They must not change who boards, when boarding resolves, gate assignment, party integrity, cutoffs, economy results, or the simulation hash.
- Keep the hull and gangway outside the playable hall, service paths, gate approaches, and required access routes. Do not add a helm, steering oar in use, or other control affordance that suggests the player operates the craft.
- The reference's spirits and river effects establish tone. Vessel detail must not obscure party, route, gate, or timetable feedback. The supernatural treatment is atmospheric, not horror.

## Vessel family

The three models share dark, practical river craft construction and a subtle spectral signature. Read them first by overall silhouette, then by shelter and window rhythm. Route liveries may vary through material properties, but must preserve each class's silhouette and shared surface language.

| Existing ID | Progression role | Provisional overall dimensions (length × beam × height) | Silhouette and deck arrangement | Lanterns and windows |
|---|---|---|---|---|
| `VESSEL_SKIF` | Early skiff | 8–12 m × 1.8–2.8 m × 2.5–4 m | A dark, narrow, shallow-draft open skiff with a pronounced rising curved prow, slightly raised stern, low gunwales, and one uninterrupted central deck. Use only enough visible bench structure to explain the passenger craft; leave a clean boarding opening on the mooring side. | One small hooded amber bow lantern and one stern pin light. No cabin windows; avoid rails or trim that break the long slender outline. |
| `VESSEL_COASTER` | Mid-size coaster | 12–20 m × 2.8–4.5 m × 3.5–5.5 m | A longer and visibly broader low-sided passenger launch. Keep the raised prow, but give it a flatter central run and a short arched canopy over the aft half, leaving a small open foredeck. One clear center aisle leads from the quay-side boarding aperture through the covered section. | Two to four amber cabin windows per visible side beneath the canopy; a restrained bow lantern and paired canopy-end lamps. Keep the forward silhouette open and low so it reads between skiff and ferry. |
| `VESSEL_FERRY` | Advanced regional ferry | 20–32 m × 4.5–7 m × 5–7.5 m | A broad covered barge-ferry with a deeper hull, rounded but legible ends, and a continuous low roof over a simple passenger saloon. Use a wide central aisle, repeated roof ribs, and one obvious quay-side boarding aperture. The roof and cabin must read as one strong mass from the fixed game camera. | Five to seven warm windows along each visible side, spaced as a clear rhythm rather than a wall of light. Place amber lanterns at both ends and at a few roof supports. Preserve dark roof panels and a visible prow between the lights. |

The manifest's hull-length ranges are the source for length targets; beam and height are added estimates for blockout and remain provisional. All three are expected to fit their authored mooring positions and the camera composition. These dimensions describe exterior appearance and spacing only. They do not specify seats, load, or capacity.

## Construction and surface treatment

- Use a dark blue-black or smoked-walnut hull, visibly built from broad plank bands and a small number of readable structural ribs. The mid and large classes can add thicker bronze prow/rail fittings; keep metal accents aged, low-gloss, and sparse.
- Use weathered blue-black timber or slate-blue roof panels on covered sections. The reference's Gothic harbor architecture informs the broader environment, not ship ornament: keep vessel trim manufactured and restrained, with no copied quatrefoils, named motifs, or exact reference details.
- Set windows and lantern glass to warm amber. Give glass a clear frame and a small controlled emission response; avoid large bloom halos that merge neighboring windows at gameplay zoom.
- Restrict cyan-teal emissive detail to a fine waterline seam, a few inlaid route marks, and the spectral wake. It should not turn the hull itself into a glowing object or be the only way its class is recognized.
- Keep plank seams, rivets, and roof ribs broad enough to survive the fixed orthographic view. Remove details that collapse to noise at the default view. Hull, canopy, windows, lanterns, and boarding opening must remain distinct in silhouette and value even with emission disabled.

## Deck, boarding, and timetable presentation

The terminal-side opening aligns to the authored mooring datum. A simple, narrow gangway may lower after the vessel reaches its mooring pose and retract before departure. It is a presentation element; it does not create a new route, access check, collision rule, or boarding delay. Keep any visible threshold low and the deck route visually continuous. Never animate a vessel through a terminal wall or across the hall floor.

Use the existing timetable lifecycle: approach and settle on the actual arrival event, hold at the authored mooring point, show only event-consistent boarding presentation, then release on the actual departure event. The vessel animation may be shortened, blended, or held at a pose when the available event window is shorter than a full authored clip. Presentation must never postpone an event or its result. If passengers are visible aboard, their appearance must follow existing boarded-party state and must not invent a count or alter party membership.

The root is one Unity unit per metre, Y-up, with +Z pointing toward the terminal. Place the root at the vessel's longitudinal centerline and nominal waterline datum. Add named child markers for `Waterline` and the quay-side `Mooring`/gangway contact point; document both offsets per model and align the mooring child to the authored marker. Keep animation root motion disabled for simulation and passenger movement. The asset manifest remains the owner of the source/runtime basenames and target asset paths.

## Water, wake, and sound

The wake is a short, tapered cyan spectral trace that begins at the stern on approach/departure and quickly softens into the existing river surface. Use a few broad ribbons or stylized foam shapes with restrained transparency and low overdraw. Keep the wake close to the hull, behind rather than ahead of the vessel, and fade it fully when the craft is moored or its departure movement has ended. It is non-colliding, does not alter water state, and never marks a route, target, or gameplay outcome.

Keep the shared ferry sound identity already specified in [Audio Design](AUDIO_DESIGN.md): a discrete river/harbor bell with a brief rope-and-hull settle on an actual arrival or departure. A soft spectral overtone may color that cue, but do not add a new warning, dispatch, or continuous motor sound. Trigger cues from the existing timetable transitions only; mute simulation-bound motion and cues while paused. Every audible cue continues to have its existing visible state equivalent.

## Mesh, materials, and integration targets

The [asset manifest](../10_Asset_Requirements/ASSET_MANIFEST.csv) supplies the existing provisional length, atlas, LOD-distance, and triangle targets. The [performance specification](../11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md) supplies the provisional whole-scene ceiling. None has been measured in Unity.

| Area | Production target |
|---|---|
| Units, axes, pivots | 1 unit = 1 m; Unity Y-up; +Z terminal-forward; root at centerline/nominal waterline; named waterline and mooring/contact markers; record each vessel's extents and marker offsets. |
| Hull length | Skif 8–12 m; Coaster 12–20 m; Ferry 20–32 m, as listed in the existing manifest. Beam and height ranges in the family table are provisional blockout guidance. |
| LOD0 geometry | Skif 8,000–10,000 triangles; Coaster 10,000–14,000; Ferry 14,000–18,000. These sit within the existing manifest's 8,000–18,000 per-vessel target and are not measured budgets. |
| LOD1 and LOD2 | Retain the main hull, shelter profile, boarding opening, and enough windows/lantern shapes to preserve class recognition. Starting targets: LOD1 at roughly 45–60% of its LOD0 triangles and LOD2 at no more than 25%. The manifest's 20 m and 40 m thresholds are provisional; confirm projected size and pop-in under the actual orthographic camera before locking them. |
| UVs and textures | UV0 only for the moving hull; no lightmap UV. Share the existing 2048×2048 `TEX_ATLAS_VESSELS` across all three. Keep route paint as material/property variants. If packed maps are needed, use sRGB albedo and linear packed normal/mask data; no unique 4K texture. |
| Materials and draw cost | Prefer one opaque shared hull material and a shared emission response for windows/lanterns; do not create a material slot per light or window. Keep transparent wake rendering separate and bounded. Confirm visible material and draw-call cost in scene profiling. |
| Collision | Hull render mesh is not passenger collision. The terminal owns its separate dock/mooring proxy and gangway presentation. Vessel visuals must not block route cells, gate approaches, or step-free paths. |
| Scene budget | Include active vessel LODs and wake in the provisional <450,000 visible-triangle whole-terminal ceiling and ≤250 visible draw calls before shadow passes. Profile the busiest authored terminal on the named target configuration before claiming a pass. |

If the silhouette cannot be read within the triangle target, simplify ornaments and surface seams before increasing the budget. Do not exceed scene targets to preserve tiny decorative details.

## Animation and acceptance

Implement the four lifecycle states already named by the asset manifest: arrive, moor, load, depart. Source clips may use 24–30 fps as a provisional authoring range. A gangway transition can be a short additive presentation track. No animation may own world position, passenger movement, timetable state, or boarding resolution.

Accept each vessel only after all of these checks pass:

1. At the reference's fixed elevated orthographic gameplay view, the three classes read as skiff, coaster, and covered ferry at the default framing. Hull, warm lamps, dark cabin, boarding opening, and cyan wake remain separable at target resolution and when emissive effects are disabled.
2. The mooring marker aligns to the quay-side contact point; the hull sits at the waterline without visible sinking, floating gap, clipping, or rotation drift. Record the model's length, beam, height, pivot offsets, and LOD counts.
3. Arrival, mooring, boarding, and departure clips are played against real authored timetable events. Test short event windows, repeated arrival/departure, pause/resume, and the same deterministic shift with presentation on and off. Timetable outcomes and simulation/event hashes must match; no animation extends or retimes the schedule.
4. The gangway and hull remain outside passenger routes, service footprints, and gate approaches. Their render mesh does not collide with passengers or change accessibility validation.
5. Inspect UV seams at the prow, waterline, roof joins, window frames, and lantern brackets. Check the shared atlas under mip reduction and compression; liveries and all three classes remain distinguishable without unique textures.
6. Review LOD transitions under the fixed orthographic camera for silhouette collapse, window popping, emission changes, and wake residue. Profile active LOD, shared materials, wake overdraw, whole-scene triangles, draw calls, and texture memory in the target Unity scene.

All three vessel records remain **design-specified; source not produced; not imported or runtime-validated** until the checks above have actual evidence. See [asset requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md) and [the asset acceptance workflow](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md).
