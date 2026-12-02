# Virtual cinematography and model-aware generation

## Separate three modes
1. Physical capture: measured camera, lens, position, light and exposure parameters; record actual setup and safety limits.
2. Controlled 3D camera: filmback, lens, focus, transform curves and renderer parameters are meaningful when supported. Define coordinate system, units, axis, start/end pose and time; check clipping, collision, near plane, occlusion and motion blur. Engine aperture may not affect exposure as on a real camera (consult the engine documentation).
3. Generative imagery: lens/lighting/camera terms often describe a visual target rather than actual controls. Don't invent model API parameters, frame counts, seed behavior or availability. Consult current provider documentation/tool schema for reference image, first/last frame, camera path, duration, aspect ratio, negative prompt, audio and edit controls. Unknown means unknown. Do not send private assets or run paid requests without approval.

## Build a model-neutral shot instruction
Lock approved IDs and exact reference revisions outside the creative description. Write a concise visual instruction: subject and action → setting/time → framing and perspective → one principal camera move and end frame → focus/lighting → essential continuity constraints. Separate dialogue/audio intent if supported; otherwise leave for post. Prefer one clear action beat per difficult clip. Supply approved start/end reference images only if supported and authorized. Treat seeds as model-specific, not portable or guaranteed identity locks.

Example (fictional, no generation): 'Medium-wide view of character A at the table, facing screen right. A raises the box lid once and pauses at the revealed note. Camera makes a slow straight push from medium-wide to medium; hold on the reaction. Window light from screen left; keep table, door, spectacles and coat consistent with approved revisions. No new objects.' Technical values belong in structured metadata only when supported or explicitly labeled descriptive.

## Cost-conscious production
Use existing approved assets and relevant frame references; do not re-upload the whole library or repeat the whole bible. Plan essential shots first, use a stable location/character look across adjacent clips, batch only if provider supports independent review. Prefer editing, trimming or an isolated pickup if it preserves approved work. Diagnose before retry: identity drift → stronger authorized reference/shorter action; geography drift → locked layout/anchor; camera failure → simplify motion or use controlled 3D; flicker → stable lighting and temporal repair; motion/contact failure → split action or revise coverage with approval. Track planned vs actual attempts/credits only from observed provider results. Stop at a budget cap or repeated unresolved failure; propose alternatives, not an automatic retry loop.

Never claim that a textual prompt, reference sheet or seed guarantees exact likeness or consistency. Review actual frames when available.
