# Character Design Guide

**Scope:** Production direction for passenger characters in *Last Stop Market* within the selected **Spectral River Harbor** environment. The [Art Direction Bible](ART_DIRECTION_BIBLE.md) governs the selected style, and the [Visual Reference Index](Visual_References/VISUAL_REFERENCE_INDEX.md) records current source provenance. This guide remains limited to character presentation and does not approve any generated image, model, animation, or other asset for production. Passenger data and outcomes remain authoritative in [content_database.json](../06_Progression_and_Content/content_database.json).

## Visual direction

Use three reusable, readable spectral silhouettes: a compact wisp, a draped cloaked soul, and an antlered guide. These are silhouette families, not passenger classes, jobs, or one-to-one aliases for simulation profiles. Mix the families across the existing visual profiles and body/build variants so no silhouette promises a particular service, route, deadline, speed, accessibility need, or outcome.

Keep the reference's clear cyan spectral read, angular low-poly construction, and small warm amber details. Characters should feel calm, familiar, and welcoming in the ferry hall. Build large faceted masses and a few clean secondary planes; keep faces abstract and friendly, with no realistic skin, detailed facial textures, or realistic eyes. Amber belongs on small accessories, seams, or jewelry and has no gameplay meaning. Do not make the figures frightening, skeletal, grotesque, or violent.

At the fixed elevated three-quarter orthographic camera, default zoom must frame the entire 12x8 hall and every gate; expanded halls reach 16x8. Design against the full-board view at 1280x720 as well as close inspection. A person should read through one strong head/upper-body shape and one broad accessory or drape mass, not thin detail. The wisp may be shorter and more compact than the other families, while staying within the existing 1.55-1.95 m character-height target. Keep the three silhouettes distinguishable when rendered small and in monochrome. Avoid narrow antlers, filigree, dangling particles, or details that merge into route overlays.

## Destination variants · D-053

Read the [shore table](../07_World_Design/WORLD_DESIGN.md#five-shores-and-crossing-rules) before modeling. Keep the Wisp, Cloaked Soul and Antlered Guide recognizable under five removable travel sets. Change the outer shape through a mantle, cape, pleats, collar or back panel. Give the Wisp a smaller matching fin or hood edge. Leave eyes, antlers, service props, hands and mobility aids clear. Keep both members of a family on the same booking.

The travel set communicates the booked shore. The existing profile, build and aid remain independent. Reuse the rig, animations and material slots wherever possible. Test all fifteen silhouette and destination combinations in motion and at board scale. Show a large symbol and written shore name on focus, with separate service and deadline cues. Avoid a crowd of floating labels. Use a static highlight for reduced motion.

## Silhouette families and build variants

| Family | Primary shape | Production notes |
|---|---|---|
| Wisp | Compact rounded or tapered core with a short, faceted lower plume | Float subtly above its floor anchor; keep its main mass compact and its outer contour broad enough to read at default zoom. It uses the common rig and bounds. |
| Cloaked soul | Tall, gently tapered mantle with a distinct hood/shoulder shape | Use a few angular cloak planes and a clear open lower contour. Keep the face in shadowed opaque geometry without horror cues. |
| Antlered guide | Upright torso and a simple branching crown silhouette | Keep branches thick and sparse at gameplay scale. The crown is an accessory, not a title, staff role, or navigation marker. |

Each of the eight visual profiles has three body/build variations: narrow, standard, and broad. Vary torso width, shoulder line, cloak volume, or plume proportion while keeping shared height bounds, rig, ground anchor, and selection bounds. Profile accessories and silhouette family are separate modules, so any profile can use any family where its accessories fit. Keep family members together as one two-person party presentation where the authored `family` type is used; its people do not create extra queue slots or routes.

## Existing profile IDs and mechanical boundaries

The asset manifest defines eight visual profiles and three body/build variations. The content database currently defines seven mechanical `passengerTypes`; `CHAR_PASSENGER_GENERAL` is visual-only variation. Preserve these IDs exactly. Use profile descriptors to select meshes/accessories only. Do not infer or change mechanics from a model, animation, accessory, color, or silhouette.

| Existing visual profile ID | Optional visual components | Must not imply |
|---|---|---|
| `CHAR_PASSENGER_COMMUTER` | Work bag or coat variation | A specific destination, ticket priority, or guaranteed on-time result |
| `CHAR_PASSENGER_DAY_TRIPPER` | Day bag or simple hat | That an optional tea/snack request was made or will be served |
| `CHAR_PASSENGER_PARCEL_PICKUP` | Parcel slip or small bag | A parcel transaction, stock availability, or completed pickup |
| `CHAR_PASSENGER_TRANSFER` | Folded document or cross-body bag | A route, departure, or service-order change |
| `CHAR_PASSENGER_FAMILY` | Adult/child pair using the shared silhouettes | Two independently routed parties or two logical queue positions |
| `CHAR_PASSENGER_ACCESS` | Optional mobility aid | The existence or absence of the authored step-free requirement; show access state with the UI's redundant icon/label/shape cues |
| `CHAR_PASSENGER_LATE_ARRIVAL` | Distinct but neutral posture or bag shape | A visible countdown, urgency bonus, or new late-arrival rule |
| `CHAR_PASSENGER_GENERAL` | Silhouette and accessory combinations already in the shared kit | Any new `passengerType` or service behavior |

The current mechanical IDs are `commuter`, `day-tripper`, `parcel-pickup`, `transfer`, `family`, `access-traveler`, and `late-arrival`. Keep their existing party size, patience, required and optional services, schedule tag, and walk ticks per cell unchanged. The content database owns those values; this guide deliberately does not create a second mechanics table. In particular, access remains data-driven, family remains one routed party, and late-arrival appearance never exposes a false timer.

## Mesh, rig, materials, and pivots

- Use one low-complexity shared passenger skeleton and a shared set of clips. Build the three silhouette families and three body/build variants as mesh and accessory variations on that rig; do not make a unique skeleton for each profile.
- Keep each single-character LOD0 mesh within the manifest's provisional 1,500-3,500 triangle range. The paired `CHAR_PASSENGER_FAMILY` presentation is provisionally capped at 7,000 combined triangles. Keep the same common rig, height range, and standard selection envelope for ordinary variants.
- Use the shared 1K character atlas, shared UV layout, and one shared opaque URP character material slot. Pack a restrained emissive mask into the atlas/material; use it for narrow cyan edge accents and small amber details. Keep most visible surface area opaque so silhouettes remain legible over floors and routes. Do not add a full transparent body, stacked translucent shells, clip-specific materials, or unique face textures.
- Use matte or softly rough surfaces with broad value separation between body planes. Spectral edge light is local and controlled; avoid bloom or transparency that washes out the hall. Keep color secondary to silhouette, accessory shape, and the UI's labels/icons/patterns.
- Use 1 world unit = 1 metre, Unity Y-up, and local +Z forward. Put single characters at a ground-center pivot at the feet; place a paired family group at the center of its shared ground contact. Floating is a visual offset above the same grid anchor, not a different navigation plane.
- Passenger render meshes do not need physics colliders and never block one another or the environment. If selection needs a hit proxy, make it a non-blocking presentation/query proxy with shared bounds. The authored grid and route state own movement and occupancy; visual shape and mobility aids do not alter pathfinding.
- Do not add LODs for the fixed-camera passengers unless target profiling demonstrates a need. Preserve the shared atlas, material, and skeleton when reviewing any later optimization.

## Animation and state inventory

Source clips use the manifest's provisional 24-30 fps authoring rate. Clip names and pose changes are presentation only. Root motion stays disabled. The simulation owns the party state and grid anchor; presentation may ease between successive authoritative anchors but may not move ahead, change a route, reserve a cell, or affect a tick, queue, service, or boarding result.

| State/event | Character presentation | Boundary |
|---|---|---|
| Arrive | Brief, quiet reveal/settle at the authored entry anchor | Start only on the authoritative arrival event; no pre-spawn or extra party |
| Walk / float | Shared in-place walk cycle; wisp gets a restrained hover/glide treatment | Grid positions and tick timing own translation; no free steering or collision avoidance |
| Wait | Calm, readable resting pose | A wait pose does not imply a queue slot or change patience |
| Queue | Stable pose at the presentation marker | Queue order, admitted capacity, and overflow remain UI/event data; characters do not occupy floor cells or queue-rail spaces |
| Service | Brief, low-amplitude interaction pose at the service marker | Begin/end only on the existing service state; the animation does not complete work or transact stock |
| Receive item/ticket | Compact handoff gesture on the corresponding completion event | Never duplicate a ticket, parcel, sale, or inventory change |
| Board | Follow the authoritative route/boarding presentation toward the assigned gate | Do not imply a new vessel assignment or change a cutoff/boarding result |
| Exit | Short fade or settle out after the authoritative exit/departure resolution | Return the visual object to the pool only after the presentation event is complete |
| Success | Small open or settled gesture with a persistent state icon/label | Show only for an existing successful event; no reward or result is created by the pose |
| Frustration / miss | Restrained lowered or folded pose, with the missed state shown in UI | Use only when the authoritative event reports the miss/failure; add no patience threshold or new passenger state |
| Idle | Still, neutral pose with at most very subtle local drift | No wandering, service, work, or progress while idle |

Pause freezes simulation-bound passenger animation and interpolation immediately. Keep the current pose, party state, and route visible; reduced-motion mode may replace any transient movement with a static state change. At 2x/4x/8x, compress or omit decorative transitions while preserving every state in the event/UI history. No per-person effect spam or fast repeating motion.

## Camera readability, pooling, and performance targets

At 1.00x default zoom, the full board and gates remain visible. Review each silhouette and all profile/build combinations in a shared-camera contact sheet at 1280x720 and 1920x1080, with route and access overlays visible. Confirm that selection, party grouping, optional mobility aids, and profile accessories remain readable without relying on hue. Use the existing magnified focus view for close inspection; do not change the default camera to make a character read.

Pool passenger presentation objects against the authored workload instead of instantiating on every arrival. A local operation is bounded at 32 parties and 48 people; family pairs remain one party for routing and queue semantics. Keep the active character/material set shared and reuse objects on exit. Network-cycle remote stations use the concise status/outcome presentation already specified in [UI/UX Design](../08_UI_UX/UI_UX_DESIGN.md); animate full passenger characters on the focus board only.

These are source specifications, not measured production guarantees. Current asset and performance documents set the following provisional checks:

| Check | Current target | Status |
|---|---|---|
| Single-character LOD0 mesh | 1,500-3,500 triangles | Provisional manifest target; no mesh produced |
| Family pair | At most 7,000 combined triangles | Provisional manifest target; no mesh produced |
| Character atlas / rig | Shared 1K atlas and skeleton across 8 visual profiles x 3 body/build variations | Design target; no asset imported |
| Passenger population | 32 parties / 48 people per local operation | Authored workload bound; confirm the authored manifest remains within it |
| Active animation instances | At most 100 simultaneous passenger/fixture instances in the scene | Provisional full-scene target; not profiled |
| Full active-terminal scene | Under 450,000 visible triangles, at most 250 visible draw calls before shadow passes, and at most 512 MB resident texture data | Provisional performance targets; no Unity runtime profile exists |
| Passenger LOD | None unless fixed-camera profiling justifies it | Do not add pre-emptively |

Check the full scene against [Asset Requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md) and [Performance Specification](../11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md). All scene and render targets remain provisional until measured on a named target PC in a release-like Unity build. The current authored population, optional attendant count, terminal view, and maximum legal fixture load must be used for that measurement; a character-only triangle count is not a scene pass.

## Rejection checklist

Reject a variant if it uses realistic or plastic human materials, detailed realistic faces, horror/gore, opaque darkness that hides the silhouette, broad transparent bodies, strong bloom, thin default-view details, visual-only gameplay states, implied timers/jobs, passenger collision, or any animation-driven movement. Reject any variant that changes an existing profile ID, adds a `passengerType`, changes an authored need/accessibility cue, or makes a state legible only through color.

## Source documents

- [Master Game Design](../MASTER_GAME_DESIGN.md) and [Project Status](../PROJECT_STATUS.md)
- Internal GameSheet instructions are maintained in `AGENTS.md` and are not included in the public partner mirror.
- [Content database](../06_Progression_and_Content/content_database.json)
- [World Design](../07_World_Design/WORLD_DESIGN.md)
- [UI/UX Design](../08_UI_UX/UI_UX_DESIGN.md)
- [Art Direction Bible](ART_DIRECTION_BIBLE.md), [Visual Reference Index](Visual_References/VISUAL_REFERENCE_INDEX.md), and [Visual Progression Specification](VISUAL_PROGRESSION_SPECIFICATION.md)
- [Asset Requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md) and [Asset Manifest](../10_Asset_Requirements/ASSET_MANIFEST.csv)
- [Performance Specification](../11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md) and [Game Feel Specification](GAME_FEEL_SPECIFICATION.md)
