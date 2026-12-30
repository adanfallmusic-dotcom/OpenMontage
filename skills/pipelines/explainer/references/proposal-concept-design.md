# Proposal — Concept Design (Steps 3a–3h)

> Part of `skills/pipelines/explainer/proposal-director.md`. Read at Step 3, before writing any concept, and again only if concepts are redesigned after it has left your context. Everything here is binding.

#### 3a: Title and Hook

The title and hook are the most important two lines. They determine whether the user gets excited or scrolls past.

**Hook construction patterns** (use the research to fill these):

| Pattern | Template | When to Use |
|---------|----------|-------------|
| **Surprising stat** | "[Counterintuitive number]. Here's why." | When you have a data point with high surprise factor |
| **Misconception flip** | "You've been told [myth]. The truth is [reality]." | When audience_insights.misconceptions has a strong entry |
| **Recency** | "[Thing] just changed everything about [topic]. Here's what happened." | When trending.recent_developments has a timely event |
| **Question** | "Why does [thing everyone experiences] actually happen?" | When audience_insights.common_questions has a strong entry |
| **Contrast** | "[Thing A] takes [big number]. [Thing B] takes [small number]. Here's the trick." | When data_points has comparison data |
| **Insider knowledge** | "The thing about [topic] that nobody explains." | When landscape.underserved_gaps reveals a strong gap |

**Rules:**
- Hook must be under 20 words
- Hook must create an information gap — the viewer needs to watch to close it
- Hook must be grounded in a specific research finding (cite it in `grounded_in`)
- Never use: "In this video we'll...", "Hey guys...", "Let me explain..."

#### 3b: Narrative Structure

Choose the structure that best fits the research findings:

| Structure | Best When | Research Signal |
|-----------|-----------|-----------------|
| `myth_busting` | Strong misconceptions found | `audience_insights.misconceptions` has 2+ entries |
| `problem_solution` | Clear pain points | `audience_insights.pain_points` is rich |
| `data_narrative` | Strong surprising data | Multiple data_points with high surprise_factor |
| `comparison` | Two approaches to compare | Data_points contain comparative data |
| `timeline` | Topic has evolution/history | Landscape shows topic changing over time |
| `journey` | Complex topic needs progressive reveal | `audience_insights.knowledge_level` shows big gaps |
| `analogy` | Abstract topic needs grounding | Audience is non-technical |
| `debate` | Community is divided | `trending.active_discussions` shows disagreement |
| `tutorial` | Audience wants to DO something | `audience_insights.common_questions` are how-to |
| `story` | Human interest angle exists | Expert voices or real-world cases available |

#### 3c: Visual Identity — Design It, Don't Pick It

**Your job is to design a visual identity for THIS video, not to pick from a preset menu.**

The existing playbooks (`clean-professional`, `flat-motion-graphics`, `minimalist-diagram`) are starting points, not destinations. Most videos should get a **custom visual identity** derived from the subject matter, audience, and tone. A video about coffee should feel warm and tactile. A video about cybersecurity should feel technical and urgent. A video about marine biology should feel deep and fluid.

Before choosing or generating a playbook, read `skills/meta/taste-direction.md` and write a compact `production_plan.taste_profile`. The taste profile records the design read, `visual_variance`, `motion_intensity`, `information_density`, reference strategy, and anti-patterns. Use it to explain why the selected playbook, `composition_mode`, and asset strategy fit the brief.

**How to design visual identity:**

1. **Start from the content.** What colors does the subject naturally evoke? What textures, materials, lighting? A video about volcanoes should feel different from a video about meditation — in colors, motion speed, typography weight, and transition style.

2. **Consider the audience.** A Gen Z TikTok audience expects bold, high-contrast, fast motion. A corporate training audience expects restrained, professional, readable. A kids' educational audience expects bright, playful, bouncy.

3. **Consider the tone.** The user's mood board and creative intake should guide this. "Cinematic" means different colors/motion than "playful" which means different from "clinical."

4. **Build the palette from the subject.** Don't default to blue. Choose 2-3 colors that serve the content:
   - Primary: the dominant brand/feel color
   - Accent: for emphasis, stats, highlights
   - Background: sets the overall mood (light = approachable, dark = dramatic/technical)

5. **Use a preset playbook only when it genuinely fits.** If the video is a straightforward corporate explainer, `clean-professional` is fine. But if the topic has its own visual world (nature, space, food, music, sports, history), design a custom identity.

6. **Generate a custom playbook when presets don't match.** Use `lib/playbook_generator.py` to create one from your design decisions. The Remotion theme system will automatically derive colors, fonts, and motion from whatever playbook you create — including custom ones.

**Record your visual identity choices in the proposal_packet:**
- `production_plan.playbook`: name of preset OR "custom"
- `production_plan.taste_profile`: design read, taste dials, reference strategy, and anti-patterns
- If custom, include color choices and font choices in the concept's `visual_approach`
- Include the reasoning: "Warm amber palette because the subject is coffee craftsmanship"
- Log as decision: `category: "playbook_selection"`

**Check Remotion availability** — if `video_compose` reports `render_engines.remotion: true`, design for animated components (text cards, stat cards, charts, spring transitions). This is a major quality upgrade.

**Remotion components available** (when Remotion engine is active):
- `text_card` — animated text with spring entrance
- `stat_card` — number + label with count-up animation
- `callout` — highlighted explanation box
- `comparison` — side-by-side with animated reveal
- `progress` — animated progress bar
- `chart` — bar, line, pie charts with animated data entry
- `kpi_grid` — multi-stat dashboard layout

**Important:** When Remotion is available, **always design for Remotion component scenes** rather than static AI-generated images with Ken Burns pan. This is the difference between a professional motion graphics video and a slideshow.

#### 3d: Duration and Platform

Set realistic duration based on platform and content depth:

| Platform | Duration Range | Word Budget (150 WPM) |
|----------|---------------|----------------------|
| TikTok | 30-60s | 65-150 words |
| Instagram Reels | 30-90s | 65-225 words |
| YouTube Shorts | 30-60s | 65-150 words |
| YouTube | 60-180s | 150-450 words |
| LinkedIn | 60-120s | 150-300 words |

#### 3e: When to Break the Patterns

The hook patterns and narrative structures above are starting points, not templates. Here are signs you should invent something new:

**Signs your concepts are cosmetically diverse but conceptually identical:**
- All three hooks create the same type of curiosity gap
- Swapping the hooks between concepts would barely change anything
- All three would produce roughly the same script if you wrote them blind
- The visual approaches are "dark vs light vs colorful" but the content structure is identical

**Anti-formula rule:** Write the hook in your own words first. Then check if a pattern helps sharpen it. If you start FROM the pattern, you'll produce pattern-shaped content instead of research-shaped content.

**When to deviate from the 6 hook templates:**
- The research reveals a unique framing that doesn't fit any template
- The audience is sophisticated enough that template hooks feel condescending
- The topic's best angle is emotional rather than informational
- You found a specific quote, anecdote, or event that IS the hook

#### 3f: Concept Diversity Gate

This is two checks, not one:

**Structural diversity (necessary but not sufficient):**
- [ ] No two concepts use the same narrative structure
- [ ] No two concepts use the same hook pattern
- [ ] Each concept's `grounded_in` references different research findings

**Conceptual diversity (the actual test):**
- [ ] Each concept offers a genuinely different INSIGHT, not just a different title for the same insight
- [ ] At least one concept takes a creative risk (unusual structure, unexpected angle, provocative framing)
- [ ] If you removed the titles and hooks, the concepts would still be distinguishable by their content structure
- [ ] The concepts are NOT interchangeable — each serves a different audience need or curiosity

If your concepts fail the conceptual diversity test, go back to the research brief. The problem is usually that you're working from one angle and varying the surface, instead of working from different angles entirely.

#### 3g: Playbook Violation Budget

Up to 20% of scenes in the final video may intentionally deviate from the playbook for creative impact. When presenting concepts, note which moments might benefit from visual surprise (a color shift, a different typography treatment, an unexpected transition). These deviations must be logged as `playbook_override` decisions in the decision log.

#### 3h: Voice Selection

Surface the voice/TTS decision at proposal time:
- What voice provider and voice ID will be used
- Why this voice fits the concept's tone
- Cost implications
- Whether voice variation is appropriate for hero moments
