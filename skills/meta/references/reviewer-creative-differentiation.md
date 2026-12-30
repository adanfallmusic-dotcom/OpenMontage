# Reviewer — Creative Differentiation

> Part of `skills/meta/reviewer.md`. Read at scene_plan and edit. Checks 5 and 6 (render runtime) are in the core file.

## Creative Differentiation Review

Run at **scene_plan** and **edit** stages. Prevents the "every video looks the same" failure mode.

### Checks:
1. **Variation check** (scene_plan only): Use `lib/variation_checker.py` → `check_scene_variation(scenes)`.
   - If verdict is "poor" (score ≤ 2): **CRITICAL** — "Scene plan lacks variety: [list violations]"
   - If verdict is "fair" (score ≤ 3): **SUGGESTION** — note specific suggestions from the checker

2. **Playbook alignment**: Is the active playbook appropriate for this content?
   - Cinematic trailer using "clean-professional" theme → flag mismatch
   - Educational explainer using "anime-ghibli" theme without user request → flag

3. **Shot language completeness** (scene_plan):
   - Every scene should have at least `shot_size` and `shot_intent`
   - Hero moments should have full shot_language (all 6 fields)
   - Flag scenes with empty shot_language as **SUGGESTION**

4. **Renderer family match** (edit stage):
   - Does `renderer_family` in edit_decisions match what was set at proposal?
   - If changed without documented reason in decision log → **CRITICAL**
