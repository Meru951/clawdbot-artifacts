---
name: ai-video-production
description: |
  Create long-form AI videos (30s+) that look real and sound human. Use this skill when:
  - Creating marketing videos with AI-generated presenters
  - Producing talking head content for ads or organic social
  - Building AI influencer content
  - Making dynamic UGC-style videos with movement and product interactions
  - Generating audio that sounds natural, not robotic
  MANDATORY TRIGGERS: AI video, talking head, video generation, AI presenter, UGC video, voice generation, text to speech, video content
---

# AI Video Production

Create long-form AI videos (30 seconds and beyond) that look real and sound human. This skill covers the full pipeline: image generation, scripting, audio, and video synthesis.

## The Pipeline

Four steps, in order. Each step must be high quality before moving to the next. A weak starting image or robotic audio ruins the final output regardless of how good the video model is.

```
Starting Image → Script → Audio → Video Generation
```

## Why This Matters for Marketing

AI video enables:
- Scalable content without filming
- Consistent brand presenters
- Rapid iteration on messaging
- Localisation (different voices, languages)
- Cost reduction vs traditional video production

The catch: most AI video looks fake. This workflow produces content that passes as real.

---

## Step 1: Create the Starting Image

The foundation. This image becomes the character in your video.

### Requirements
- High resolution, realistic quality
- Character should look like a real person
- Include the setting/background you want
- No stylised or artistic rendering (video model may interpret as stylised)

### Tool: Nano Banana Pro

Available in:
- Google AI Studio
- Gemini
- Google Flow
- Third-party providers

**Key technique:** Use JSON colour coding to avoid the standard greyscale output. Start with a base JSON template, then prompt an LLM to modify settings while keeping the colour values.

### Quality Check
Before proceeding: does the image look like a photograph of a real person? If it looks AI-generated or stylised, regenerate. The video model amplifies any unrealistic elements.

---

## Step 2: Generate the Script

The words your character will speak.

### Recommended Models
- **Claude** — Best for natural dialogue
- **Kimi K2** — Strong alternative

### Script Principles

**Sound like a real person talking, not an ad.**
- Use contractions (I'm, we're, don't)
- Include filler words sparingly (well, so, actually)
- Vary sentence length
- Avoid marketing jargon

**Keep it simple.**
- One idea per sentence
- Short paragraphs
- Natural pauses built in

**Match the character.**
- Age-appropriate language
- Consistent personality throughout
- Believable for the visual character

### Process
Work back and forth with Claude until it sounds right. Read it aloud. If it sounds like copy, rewrite.

---

## Step 3: Generate the Audio

**This is the most critical step.** The audio makes or breaks realism. Perfect video with robotic voice = instant scroll-past.

### Tool Hierarchy

| Tool | Quality | Cost | Best For |
|------|---------|------|----------|
| ElevenLabs v3 | Highest | Higher | Best quality when set up correctly |
| MiniMax | Very good | $5/month | Easiest option, natural cadence |
| Qwen3-TTS | Good | Free (local) | Open source alternative |

### MiniMax (Easiest Option)

The most user-friendly for realistic voices. Default output is already good — natural cadence, human flow.

**Two options:**
1. **Pre-made voices:** Login → Text to Speech → Pick from library → Generate
2. **Custom voices:** 
   - Voice Design: Describe what you want, MiniMax generates it
   - Voice Clone: Upload 10-second audio clip, MiniMax recreates that voice

**Why MiniMax works:** Voices sound like someone in a room, not a studio. Too-polished voices feel fake.

### ElevenLabs v3 (Highest Quality)

When used correctly, ElevenLabs v3 is superior. But most people get terrible results because they use it wrong.

**What NOT to do:**
- Don't use pre-made voices (too generic, too polished)
- Never use speech-to-speech or voice changing (ruins quality)

**The right way:**

*Option 1: Voice Design*
1. Upload photo of your AI character to Gemini
2. Use voice design prompt to generate voice description
3. Critical: prompt must include instructions for voice to sound "in the actual room"
4. Paste prompt into ElevenLabs Voice Design
5. Pick best of 3 generated options

*Option 2: Instant Voice Clone*
1. Find video with exact voice quality you want
2. Extract 10-30 second audio clip
3. Upload to ElevenLabs Instant Voice Clone
4. ElevenLabs creates custom voice from sample

### Qwen3-TTS (Open Source)

Solid local option. Quality isn't quite MiniMax/ElevenLabs level, but surprisingly good. Run on your own system.

### Audio Quality Check
- Does it sound like a person, not a robot?
- Is the pacing natural (not too even)?
- Are there subtle imperfections that make it human?
- Does it match the visual character?

---

## Step 4: Generate the Video

Two approaches depending on content type.

### Talking Head Videos (Standing/Sitting, Minimal Movement)

**Recommended models:**
1. **InfiniteTalk** — Best all-around, open source
2. **VEED Fabric 1.0** — Higher quality, more expensive
3. **Wan 2.2 Voice-to-Video** — Open source, decent quality

**Access via:**
- WaveSpeed.ai (lowest price, easiest for beginners)
- Cloud rigs: Comfy Cloud, RunningHub, Floyo, RunPod

**Process on WaveSpeed.ai:**
1. Upload starting image
2. Attach audio file
3. Click generate
4. Done

If starting image and audio are good, output should be correct.

### Dynamic UGC Videos (Movement, Product Interaction, Scene Changes)

For videos beyond static talking heads — walking, jumping, using products, moving through scenes.

**Tool: Sora 2 Storyboard**

Generates 25-second realistic AI videos with full movement control.

**Process:**
1. Create starting frame
2. Input to Sora 2
3. Use Sora 2 Storyboard guide in Claude to adapt script
4. Generate with scene-by-scene control

This method enables:
- Dynamic movement
- Product interactions
- Scene transitions
- Complex actions

---

## Workflow Summary

### For Talking Head Content
```
1. Generate realistic character image (Nano Banana Pro)
2. Write natural script (Claude)
3. Generate realistic audio (MiniMax or ElevenLabs v3)
4. Synthesize video (InfiniteTalk via WaveSpeed.ai)
```

### For Dynamic UGC Content
```
1. Generate starting frame (Nano Banana Pro)
2. Write scene-by-scene script (Claude)
3. Generate audio (MiniMax or ElevenLabs v3)
4. Create storyboard and generate (Sora 2)
```

---

## Quality Checklist

Before publishing any AI video:

- [ ] Does the face look real, not waxy or uncanny?
- [ ] Are lip movements synced to audio?
- [ ] Does the voice sound human, not robotic?
- [ ] Is the pacing natural?
- [ ] Would a casual viewer think this is real?
- [ ] No obvious glitches or artifacts?

---

## Use Cases for Editrix Marketing

**Paid ads:** Product explainers, testimonials, feature demos
**Organic social:** LinkedIn thought leadership, behind-the-scenes, tips
**AI influencer:** Consistent brand character for ongoing content
**Localisation:** Same video in multiple languages/voices

---

## Tools Reference

See `references/tools-guide.md` for detailed setup and usage for each tool.

## Cost Estimates

See `references/cost-breakdown.md` for pricing across tools and use cases.
