# AI Video Production — Prompting Guide

Prompts and techniques for each stage of the pipeline.

---

## Image Prompting (Nano Banana Pro)

### Character Portrait Prompt Structure

```
[Physical description], [clothing], [expression], [lighting], [background], photorealistic, high resolution, natural lighting

Avoid: artistic, stylized, illustration, painting, drawing, anime
```

### Example Prompts

**Professional presenter:**
```
30-year-old woman with brown hair in a loose bun, wearing a cream colored blouse, warm friendly smile, soft natural lighting from a window, modern minimalist office background with plants, photorealistic, high resolution, looking directly at camera
```

**Casual influencer:**
```
25-year-old man with short dark hair and light stubble, wearing a grey t-shirt, relaxed confident expression, natural daylight, clean white background, photorealistic, candid feel, eye contact with camera
```

**Expert/thought leader:**
```
45-year-old woman with silver-streaked dark hair, wearing navy blazer over white shirt, thoughtful engaged expression, professional studio lighting, neutral grey background, photorealistic, executive portrait style
```

### JSON Colour Coding

When using JSON templates, preserve colour parameters:

```json
{
  "color_profile": {
    "skin_tone": "warm",
    "lighting_temp": "5500K",
    "saturation": "natural",
    "contrast": "medium"
  }
}
```

Ask Claude: "Modify this JSON for [your scene] while keeping the colour profile values intact."

---

## Script Prompting (Claude)

### Initial Script Request

```
Write a 30-second script for a video about [topic].

The speaker is [character description].
The tone should be [casual/professional/enthusiastic/etc].
The goal is [what you want the viewer to do/feel/understand].

Requirements:
- Sound like a real person talking, not an ad
- Use contractions
- Vary sentence length
- Include natural pauses
- No marketing jargon
- No lists of three
```

### Refinement Prompts

**Too formal:**
```
Make this more conversational. How would you actually say this to a friend?
```

**Too long:**
```
Cut this to 25 seconds. Keep only the most important points.
```

**Sounds like an ad:**
```
This sounds like marketing copy. Rewrite it as if you're giving genuine advice, not selling something.
```

**Missing personality:**
```
Add more personality. This person is [describe character traits]. Let that show in how they speak.
```

### Example Script Output

**Topic:** Why Editrix matters for publishers

```
Look, I spent twenty years editing books the traditional way. Manuscript after manuscript, catching the same errors, enforcing the same style rules.

It's not that the work was hard. It was that so much of it didn't need me. The pattern-matching, the consistency checks — that's mechanical.

So I built Editrix. AI handles the mechanical stuff. I handle the judgment calls. That's the balance.

If you're an editor drowning in repetitive work, maybe we should talk.
```

---

## Voice Design Prompting (ElevenLabs)

### Character-to-Voice Prompt

Use this with Gemini after uploading character image:

```
Look at this image and design a voice for this person.

Describe:
1. Estimated age range
2. Vocal pitch (high, medium, low)
3. Vocal texture (smooth, gravelly, warm, crisp)
4. Resonance (chest voice, head voice, nasal)
5. Speaking pace (fast, measured, deliberate)
6. Energy level (calm, energetic, intense)
7. Any accent or regional characteristics
8. Unique vocal qualities

Important: The voice should sound like it's being recorded in a regular room, not a professional studio. Natural room acoustics, not broadcast quality. Some breathiness and imperfection is good — too polished sounds fake.
```

### Example Voice Descriptions

**For professional woman, 35:**
```
A warm, confident female voice in her mid-30s. Medium pitch with a slight huskiness. Measured speaking pace — she thinks before she speaks. Professional but approachable, like a trusted advisor rather than a corporate spokesperson. Slight smile in the voice. American neutral accent with no strong regional markers. Natural room acoustics, not studio-polished.
```

**For casual male creator, 25:**
```
Young male voice, early-to-mid 20s. Medium-high pitch, energetic but not hyper. Fast-casual speaking pace with natural pauses. Sounds like he's talking to friends, not performing. Light, slightly breathy quality. Generic American accent, could be from anywhere. Recording quality should feel like a phone video, not a podcast.
```

---

## Sora 2 Storyboard Prompting

### Scene Description Structure

```
[Camera description] [Character action] [Environment details] [Timing/pace]
```

### Example Storyboard

**Video concept:** Person walks into frame, talks to camera, holds up product

```
Scene 1 (0-5s):
Medium shot of empty modern kitchen. Natural morning light through window. A woman in her 30s walks into frame from the left, stops at center, faces camera. Casual confident posture.

Scene 2 (5-15s):
Same shot, continuous. Woman speaks directly to camera with natural gestures. Occasional head tilts and eyebrow raises for emphasis. Background remains static.

Scene 3 (15-22s):
Woman reaches off-frame to her right, brings a coffee mug into frame. Holds it at chest level, gestures toward it while speaking. Natural product demonstration, not forced.

Scene 4 (22-25s):
Woman takes a sip from mug, lowers it, gives small satisfied nod to camera. Slight smile. Cut.
```

### Tips for Sora Prompts

- Be specific about camera angle and movement
- Describe character action with verbs ("walks," "reaches," "holds")
- Include timing estimates for each scene
- Maintain character consistency across scenes
- Describe the mood/energy, not just actions

---

## Common Mistakes to Avoid

### Image Prompts
- ❌ Using style words (artistic, stylized, illustration)
- ❌ Vague descriptions ("a nice person")
- ❌ Ignoring lighting and background
- ✅ Specific, realistic descriptions
- ✅ Natural lighting references
- ✅ "Photorealistic" as key modifier

### Script Prompts
- ❌ Asking for "professional marketing copy"
- ❌ Providing too many requirements at once
- ❌ Not specifying character personality
- ✅ Asking for "how a real person would say this"
- ✅ Iterating until it sounds natural
- ✅ Reading output aloud to test

### Voice Prompts
- ❌ Requesting "professional broadcast quality"
- ❌ Describing only demographics, not character
- ❌ Forgetting about room tone
- ✅ Including room/recording context
- ✅ Describing vocal texture and personality
- ✅ Requesting natural imperfections

### Video Prompts
- ❌ Vague action descriptions
- ❌ Ignoring camera position
- ❌ Trying to do too much in one scene
- ✅ Specific, timed scene descriptions
- ✅ Consistent character across scenes
- ✅ Simple actions, well-executed
