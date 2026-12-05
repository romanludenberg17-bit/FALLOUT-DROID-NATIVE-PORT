# Fallout Droid Native — CHANGELOG

## 2.0.0-alpha58 (357)
- alpha57's intro video taken out again (the owner changed his mind); this build goes on
  from alpha56.
- Language: Russian or English for the whole app — the launcher, the setup, the Android
  screens (settings, controls editor, saves, mods, the in-game panel, loading tips) and the
  engine's own menus (its `language` setting follows the app). Chosen on the first setup
  screen and in Settings → Appearance; until chosen, Russian on a phone in Russian,
  Ukrainian or Belarusian, English elsewhere (`util/L.java`).
  - Launcher: every Russian text of the page has an English one (`assets/ui/i18n_en.js`,
    801 texts: the interface, the 52 guides, the mod store, the setup, messages); a small
    script replaces them as they appear, texts set later by the scripts and alerts
    included, capitals kept. Checked in a browser: no Russian left on any tab, guide or
    dialog opened.
  - Android screens: 418 texts through `L.t(ru, en)`.
- First setup screen: a new first step, the language (two large cards); each step slides in
  from the side it was moved to, its lines come in one by one, the step list's current row
  grows in, a progress bar runs to the step reached, the title flickers like the game's
  terminals, the main button breathes and every button gives under the finger.
- Launcher animations: tabs and settings sections slide in with their cards one by one,
  the first screen comes in piece by piece, buttons squeeze and ripple from the touch,
  dialogs pop in, the PLAY button breathes with a passing sheen. Less motion when the
  system asks for it.

## 2.0.0-alpha56 (355)
- Crash with TAA on a phone fixed (a tester's report, alpha55, Snapdragon 8 Gen 5: "the
  game stops", Vulkan validation in `taa_pass`, "Attachments have differing sizes: 1100 x
  504 … 1650 x 756"). The TAA history was sized by the view's viewport, while the pass
  writes it beside the picture, whose texture is larger when the phone's dynamic resolution
  draws into part of it. The history now takes the picture texture's size. The same
  mismatch is a likely cause of the black streaks trailing behind impact dust with TAA (not
  seen on a phone since; TAA stays above the phone tiers for its cost).
- Graphics ceiling checked every frame after the frame's changes (alpha55: twice a second,
  so a TAA chosen on the page drew for up to half a second before going back to FXAA, which
  is when that crash came).
- Seen in the same report: the automatic setup took the High profile on its first start (8
  rows changed); New Vegas ran 50-59 FPS where alpha54's Custom rows (native resolution,
  TAA) ran 30-40.
- Heat: a hot phone also gets a lower frame-rate ceiling (Hot 50, Critical 45 FPS; the
  player's own lower cap stands) besides the lower resolution it already got; the same
  phone went from Hot to Critical in two minutes at 60 FPS. Logged as `android: frame-rate
  cap …`.
- Memory, as Android asks of apps: the activity passes Android's memory warnings
  (`onTrimMemory`, `onLowMemory`) to the engine. Running low or the game left for another app
  presses the asset caches (unused entries go after 10 s, at most 48 per cache); running
  critical or the process in the background lets go of every unused model, texture and
  actor part at once; for 30 s, then the RAM check decides again (`memory budget:
  Android's memory warning …`). A process that gives memory back is killed later by the
  low-memory killer (the reports end many runs with signal 9).
- Frame log, every 10 s in play: the GPU's time in its costliest passes (timestamp
  queries), the physics steps' load and the lights drawn, so a report from a gunfight shows
  whether the frame goes to the GPU, the physics or the lights.

## 2.0.0-alpha55 (354)
- Automatic graphics setup and a ceiling per phone, both games (each game's home keeps its
  own): the launcher reads the phone's tier from the chip's class, the CPU's top clock and
  the RAM (`DeviceProfile.performanceTier`, passed as `NVPORT_TIER`): High (Snapdragon 8 Gen
  3 and up, Dimensity 9300+, Exynos 2500 with 7 GB+), Medium, Low, Potato (the weakest GPUs,
  under 3.5 GB of RAM, or no core of 2 GHz). An unknown chip of the low class with a 3 GHz
  core, 8 cores and 8 GB is Medium.
  - The first start on a phone (and the first after its tier changes) takes the tier's
    graphics profile, row by row through each row's own setter (`graphics profile:
    automatic setup …`; `<home>/graphics_tier.txt`).
  - No graphics row may ask more than the tier's profile: a row set above it, on the page or
    by an old INI, goes back to the profile's value (`graphics cap: <row> held …`, once per
    row); choosing a profile above the tier takes the tier's. Never Ultra on a phone: the
    tester's Snapdragon 8 Gen 5 at native resolution with TAA ran 30-40 FPS and went from
    Hot to Critical in two minutes.
  - TAA is above every phone tier (High allows FXAA): with TAA the impact dust and debris
    drew as black streaks trailing away from the camera (gone in the tester's video with
    FXAA). TAA itself is not fixed for particles.

## 2.0.0-alpha54 (353)
- Huawei Maleoon (Kirin 9000S, Maleoon 910): meshes prepared on the CPU, as on Adreno 8xx.
  A tester's report (alpha49, HUAWEI ADY-LX9) shows Fallout 3 ending with SIGSEGV about a
  second after the main menu's first frame, six runs in a row, with Bevy's GPU preparation and
  culling on: the place and way the Adreno 8xx lost the device before alpha47. Not yet seen
  running on that phone; `fdgpu` still chooses per phone.
- GPU family `maleoon` (Huawei's PCI vendor 0x19E5) in the run log and `gpu_family.txt`; it
  was "other".
- Test toggles removed (the owner: no workarounds in the build): console `fdgpu`, `fdskin`,
  `fddecals`, `fdshadows`, their files (`gpu_preprocess.txt`, `skinning.txt`, `decals.txt`)
  and the launcher's `NVPORT_GPU_PREPROCESS` / `NVPORT_SKIN_UNIFORM`. The engine decides from
  the Vulkan device it runs on: meshes prepared on the CPU on Adreno 8xx and Maleoon, Bevy's
  choice elsewhere; joints from uniform buffers on Adreno 6xx and older (decided from the
  device's own name at the first start, no longer from the previous run's file); impact
  decals always forward decals (the flat-quad mode and its code are gone).

## 2.0.0-alpha53 (352)
- Textures blinking to other textures or to white, and the white "square" at a shot (both
  games): found in Bevy's CPU mesh-building path, which phones without GPU preprocessing use
  (Adreno 8xx since alpha47, old Adreno, Mali). That path took each mesh's material binding
  (bind group and slot) at extraction, before the frame's materials were prepared. A material
  made that frame (a shot's flash, light and impact; every cell streamed in) had no binding
  yet and got group 0 / slot 0, another material's; a material re-made with new textures had
  moved to a new slot while its meshes kept the old one, freed or given to another material.
  For that frame those meshes drew another material's textures or an empty bindless slot's
  white fallback. The tester's video shows it frame by frame: the white areas at a shot
  follow the ground, a lamp post and the inside of a wrecked car exactly, and change shape
  every frame; building fronts switch between two looks frame to frame. The bindings are now
  read again once the materials are prepared, before the draws are batched, as the GPU path
  does (`materials: … corrected before drawing` once in the run log when it happens).
- `fdbindless` removed: it changed only the material allocator, not the bind group layout,
  so it was no real test (and did not help, the tester's report).

## 2.0.0-alpha52 (351)
- No impact decal within 48 units of the camera: a forward decal there lies round the
  camera and covers the whole screen (players' reports: a huge square at a shot).
- Console `fdbindless on|off` (next start; `materials: …` in the run log): one bind group per
  material instead of Bevy's bindless slabs, whose empty slots hold the white fallback
  image — the test for far buildings and a muzzle flash drawn white (a tester's New Vegas
  video, Freeside). Bindless stays on by default until a tester's run says otherwise.

## 2.0.0-alpha51 (350)
- Phone sun shadows: every cascade drawn every frame again. alpha50's staggered schedule
  (merged from the owner's change) brought back what alpha35 had: pale vertical stripes over
  the whole screen and shadows coming and going (a tester's video outside Vault 101).
- Adreno 8xx: meshes prepared on the CPU again (alpha50 had GPU preparation without culling);
  the CPU path is the one with which Fallout 3 stopped losing the GPU device. `fdgpu` still
  chooses per phone.

## 2.0.0-alpha50 (349)
Built; physics host tests 127 pass (2 ignored); script tests pass. No Android device here:
nothing below was seen running.
- Switching Fallout 3 / New Vegas no longer stops the app: both games run in the one
  ":game" process and the engine starts only once per process (winit's event loop, global
  state); the other game left in the background made the new one start inside it. The
  launcher now ends that process and starts the new game once it is gone (the same game
  alive is brought back as before).
- Subtitles of lines said nearby are drawn over play only: they stayed over the Pip-Boy,
  inventory, terminals and the pause menu. The lines go on being said; their subtitles
  come back when the menu closes.
- Adreno 5xx/6xx (Snapdragon 778G's 642L: characters drawn as a floating head): skinned
  shapes read their joints from uniform buffers (Bevy's own path where storage buffers are
  missing) instead of storage buffers. Chosen by the Vulkan device's name the engine wrote
  on the run before (`gpu_name.txt`), else by the chip; console `fdskin
  uniform|storage|auto`. Run log: `skinning: joints read from …`. Unverified on a 778G.
- GPU naming in the launcher: the Vulkan device's own name when known; an unknown chip is
  "Unknown", no longer taken for a Mali.
- Merged the owner's changes of 2026-11-25: Fallout 3 keeps room culling on the low class;
  Helio G100 named; the low class's base height 480; ETC2 transcoding in its fast mode;
  asset caches kept by the phone's RAM (15-90 s, 64-256 entries) instead of the least;
  phone sun shadows drawn on a schedule again (near every frame, middle every 2nd, far
  every 4th); Adreno 8xx: GPU preprocessing without GPU culling (was the CPU path). The
  patch's broken hunk headers (`+0,N` for new files) are regenerated.
- Found, not changed: NPC hit volumes take no physics contacts by design, so a held cart
  passes through an NPC. Giving living actors contact colliders broke rapier 0.36's
  persistent-island check in the crowd tests every way tried; a regression test is kept
  (ignored) for when rapier allows it.

## 2.0.0-alpha49 (348)
Built; the new texture rule's unit test passes; the launcher's scripts parse and its header
was rendered in Chromium at a phone's size. Nothing verified on a device.
- Texture Quality (Very Low, Potato) no longer drops levels of effect, decal, particle,
  water and sky textures: a particle atlas (4×4 frames of smoke and dust) shrunk five levels
  left each frame two texels wide, so a hit's dust fell as dark blocks, a muzzle flash
  became a soft square, decal sheets smeared and the water's wave noise went flat (the
  "glass" water). Interface, fonts and distant LOD were already kept.
- Launcher: a radio in the top bar (no cover): eight songs with their proper titles, a new
  order at every start, "next" picks a random other track and shuffles again; pause/play,
  a progress line, the title scrolling when long. The background song (City of Ruin) and its
  settings row are removed.
- Launcher trailers: the hidden second video no longer holds a decoder; the home trailer is
  reloaded and started when it errors, stalls, stops moving or the launcher comes back from
  the game; a script error at start (a missing function) that stopped the start-up code
  before the trailer's controls were set up is fixed.

## 2.0.0-alpha48 (347)
Built; the script engine's host tests pass (194 of 194); the NVCS skeletons parse with the
engine's NIF reader. Nothing below verified on a device yet.
- alpha47's CPU mesh preparation on Adreno 8xx is kept: the tester's Fallout 3 runs since
  then start and play without a lost GPU device (alpha8-46 lost it at the main menu).
- Impact decals: projected again (Bevy's forward decals, clipped by the depth they land on)
  instead of alpha24-47's flat quads lifted off the surface, which stood off curved bodies
  as squares. Console `fddecals flat|projected` chooses for the next start.
- Water: the run log says once whether the water pipeline reads the depth prepass
  (`water: pipeline DEPTH_PREPASS …`); without it the water takes everything behind it
  for open sky and draws its deep colour opaque (the turquoise "glass").
- Name menu (both games): an on-screen keyboard under the box on phones, drawn like the
  box's own Ok button (its font, the HUD colour: amber in New Vegas, green in Fallout 3,
  bracket outlines): digits, ЙЦУКЕН / QWERTY (a key switches), space, hyphen, rub out.
- Fallout 3 keeps its crosshair while aiming, as the original (its aim only zooms).
- Script extenders: mods see FOSE 1.3 beta 2 (its last release; GetFOSEVersion/Revision/Beta
  were missing) and xNVSE 6 at revision and beta 99 (GetNVSEVersionFull 6.9999), so "at
  least" checks pass. Functions NVForever does not have stay logged by name.
- A dead actor made a radio (an Enclave eyebot's broadcast) goes silent.
- Run log: every body part data's explode chances and flags, once, at the first
  dismember roll (to compare a robot's with a human's; the eyebot's wreck did not explode).

## 2.0.0-alpha47 (346)
Built; unit tests of the new texture shrink and GPU family code pass. Nothing verified on a
device: no Android phone or game data here.
- Texture Quality is never applied while playing: the live re-read of alpha45-46 is removed
  (module `texture_live.rs` and nvf-assets' `set_mip_skip`/`held`/`reread` deleted). A choice
  is only kept (`texture_quality.txt`); the row shows "… (after restart)" until the next
  start, which reads every texture at that quality before the world's are loaded.
- Very Low and Potato also shrink DXT textures stored without smaller levels (they had none
  to skip and stayed full size): decoded, box-filtered by the dropped levels (at least 8
  texels a side), with a mip chain, as RGBA8 (a 1024² DXT1 of 512 KB becomes 32² at Potato).
  Interface, HUD, Pip-Boy, fonts and distant LOD keep every level as before.
- Lost GPU device (Adreno 829, both games; Fallout 3 every time ~3 s after its main menu
  opens over Vault101d, also in alpha8 already): the driver gives no fault data
  (VK_EXT_device_fault: 0 records). Experiment: Bevy's GPU mesh preprocessing/culling
  (compute + indirect draws) is off on Adreno 8xx phones, the CPU path Bevy itself uses on
  Adreno 730 and older; logged `gpu preprocessing: …`; console `fdgpu none|preprocess|culling|auto`
  chooses for the next start. Not verified.
- The "pipeline … could not be loaded" errors of alpha46 were the shadow census's own
  mistake: a pipeline waiting for its shader (Bevy compiles it once the shader is in) was
  counted as failed. Only real failures are logged now.
- Graphics profiles: the launcher wrote distances (1.000), light shafts, AO, water effects,
  water reflections, terrain and haze rows into NVForever.ini at every start, over the
  game's own choices (a Potato profile read Custom after a restart and drew everything).
  They are first values only now; the game's settings own them (the GPU safe mode still
  forces its values).
- Thermal Adaptive Mode (Normal, Warm, Hot, Critical) from Android's thermal status and
  headroom: the dynamic resolution's top falls to 85/75/65 % of the chosen resolution and
  comes back as the phone cools; `thermal:` lines in the run log, the mode in every frame
  log line; hitch lines name the pipelines compiling at the time.

## 2.0.0-alpha46 (345)
Built and checked by compilation only; nothing here verified on a device yet.
- GPU detection from the Vulkan device (not the phone's name): run log `gpu:` lines with the
  GPU name, PCI vendor id and family (Adreno, Mali, Xclipse, PowerVR; an unknown GPU stays
  "other"), driver, Vulkan API version, enabled extensions, memory heaps; kept in
  `gpu_family.txt` for the launcher.
- Memory every 30 s, three sources never mixed: `memory: Vulkan budget/usage (driver,
  VK_EXT_memory_budget) | wgpu allocated/reserved (wgpu allocator report) | process RAM
  (/proc/self/statm)`, "not available" where a source gives nothing.
- A GPU buffer that cannot be mapped at creation (lost device or no GPU memory) is logged
  and goes to the device-lost handler instead of panicking ("Failed to get mapped range …
  GpuClusterableObjectIndexListsStorage" was that panic: the buffer's name was only the next
  one made, not a cause).
- An updated GPU asset (texture, material, mesh) keeps its previous version until the new one
  is uploaded: before, an update waiting for the frame's upload budget left it missing for
  those frames, and the meshes using it were not drawn (blinking).
- Sun shadows: the light turns every frame again (the game-minute steps since alpha33 moved
  every shadow by ~4 texels every ~2 s); dynamic resolution keeps the screen's exact aspect
  at every step (a rounded aspect refitted the cascades to a new texel size and moved every
  shadow edge at each step).
- Shadow diagnostics: `shadow census:` lines every 10 s (sun on/off flips, frames without
  cascades, light steps, cascades, casters; cloud image present; shader pipelines waiting or
  failed, each failure named); console `fdshadows off|sun|cloud|both` for the four tests.
- Texture Quality switching: one job at a time; a new choice drops the batch on its way and
  starts over; a texture that fails keeps its picture; over a quarter failing puts the
  previous quality back and reads it again; progress shown in the row ("Medium (120/900)").
- Graphics Profile row: Ultra, High, Medium, Low, Potato over the real rows (textures,
  resolution, dynamic resolution, sun shadows and distance, object/actor/item/tree/grass
  distances, grass, water, bloom, glow, eye adaptation, light shafts, cloud shadows, AO,
  anisotropy, anti-aliasing); Custom when any row differs; Reset to Default (this phone's
  profile by class and RAM). The stored row never re-applies at the start: rows are kept
  on their own.

## 2.0.0-alpha45 (344)
- Texture Quality in the game's settings: Ultra, High, Medium, Low, Very Low, Potato (0–5 mip
  levels dropped), applied at once without a restart: every world texture held is read again
  on a worker thread in batches of 24 and put back under its own handle; the old GPU texture
  is freed once the materials sampling it are bound again. Interface and distant-LOD textures
  keep every level. The run log reports the count, the time and the GPU size before/after
  (`texture quality: …`). Not verified on a device. The names moved one step: the former
  "High" (0) is now "Ultra".

## 2.0.0-alpha44 (343)
- Garbage geometry (stretched white/magenta triangles, the large brown sphere) fixed: alpha43's
  "no Pip-Boy warm-up under the loading screen" is reverted — without the warm-up the hidden
  Pip-Boy rig stayed in the draw phases with no skin data.
- Loading screen sends GPU uploads without a limit again (as upstream); 16 MB/frame in play.
- Lost GPU device: VK_EXT_device_fault is enabled where the driver has it, and on a loss the
  run log gets the driver's fault description, faulting addresses and vendor codes
  (`device lost: …` lines) — to find the cause instead of guessing. Not verified on a device.

## 2.0.0-alpha43 (342)
- No Pip-Boy warm-up under a phone's loading screen (its screen camera put away was followed
  by a lost GPU device ~2 s later on Adreno 8xx).
- A child worldspace with Use Land Data takes the parent's land on every square, its own
  never read, as the original does (TESWorldSpace::FindParentFile, f3_decomp) — FO3 Megaton.
- Mod installer: RAR 1.5–4 (junrar), an archive inside an archive, archives without Data
  folders refused with a message instead of being put loose in Data.

## Fallout Droid NV Classic 1.3.4 (30) — the static-recompile port
- API tracing opt-in again (/sdcard/FalloutDroidNV/trace), off by default.

## 2.0.0-alpha42 (341)
- Pipeline prewarm off on phones: every mesh of the loaded cells was drawn unculled under the
  loading screen (frames of 11 s on an 8 Elite, a 61 s screen, then a lost GPU device).
- Main pass keeps "nearer or equal" depth on phones (no "equal" test against the prepass,
  no prepass coverage): mobile shader compilers gave holes and flickering texels.
- Dynamic Resolution (game settings, on by default): 70–100 % of the chosen resolution by
  the frame time, 8 % steps every 3 s of play.

Only changes that are in the code. "Not verified on a device" marks what was built and
checked statically but not yet confirmed by a tester.

## 2.0.0-alpha41 (340)
- Console `fxtest`: three test cards before the camera (opaque red, blended green, added
  blue) to find why blended/added effects (muzzle flashes, explosions, blood, decals) are
  invisible on phones. alpha38's census showed those effects are queued for drawing.
- Console `fdland off|on`: a child worldspace takes no land from its parent (from the next
  start) — the experiment for FO3 Megaton's slabs; the run log lists the squares that took
  the parent's land.

## 2.0.0-alpha40 (339)
- Game settings: Resolution (360p–1080p, native), applied at once.
- Texture Quality: High, Medium, Low, Ultra Low, Potato (applied at the next start).
- Phone Preset: Ultra Low / Potato (textures, no shadows, reflections, water effects,
  grass, glow; draw distances kept).

## 2.0.0-alpha39 (338)
- Console `fdtest`: a test character (weapons, armour, ammo, perks, S.P.E.C.I.A.L. 10,
  skills 100, the dog, a trip to the middle of the map). Not verified on a device.
- Galaxy S25 Ultra profile without the desktop effects (a freeze on going outdoors).

## 2.0.0-alpha38 (337)
- Run log: transparent-phase census every 10 s.

## 2.0.0-alpha37 (336)
- A repeated lost GPU device after a start-over retries once with a light picture for that
  start only; no restart loop, the player's settings untouched.

## 2.0.0-alpha36 (335)
- GPU uploads always limited on phones (64 MB/frame loading, 16 MB playing).
- Late meshes retried up to ~70 s (Megaton walls missing on Mali).
- Phones never hold shadow cascades; shadow resolution, terrain and fine shadows hidden.
- Loading overlay removed after its draw (ContentFrameLayout crash).
- Cloud shadows on by default on strong chips; low class: CAS sharpening, no FXAA.

## 2.0.0-alpha35 (334)
- mimalloc built with local-dynamic TLS (alpha33/34 did not start); the build refuses a
  STATIC_TLS engine.

## 2.0.0-alpha33 / 34
- VATS part highlight drawn in the world pass on phones (no mask camera).
- Sun light turns in game-minute steps on phones (stable shadow texel grid).
- Decal quad with tangents; Pip-Boy radio state saved; Rust heap on mimalloc.
- Strong chips: full graphics rows, no automatic downgrade after a crash; Texture Quality.
- S25 Ultra profile; body-texture warning for body replacers.

## 2.0.0-alpha29 – alpha32
- Mali auto-exposure alignment guard; Scudo spare heap; console text bar; save over slots.
- ETC2 transcoding on GPUs without BC; frame log; big-core threads + ADPF.
- FOMOD installer, .7z mods, Data root at any depth, replacer gating.
- Automatic report upload (needs a token); low class 60 FPS cap and 120 Hz display mode.

## Open (handoff)
- Blended/added effects invisible (decide from `fxtest`).
- FO3 Megaton land (decide from `fdland off`), missing walls/collision.
- Shadow flicker that remains, cloud shadows on characters.
- FO3 iron sights (no sighting node in FO3 weapon models).
- Repeating GPU device loss a few seconds after a load on Snapdragon 8 Gen 5.
- Mali/Xclipse profiling from tester frame logs.
