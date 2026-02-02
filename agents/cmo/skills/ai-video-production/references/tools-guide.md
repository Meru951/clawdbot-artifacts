# AI Video Production — Tools Guide

Detailed setup and usage for each tool in the pipeline.

---

## Image Generation

### Nano Banana Pro

**What it is:** Image generation model optimised for realistic human portraits and scenes.

**Where to access:**
- Google AI Studio (aistudio.google.com)
- Gemini
- Google Flow
- Third-party API providers

**Key technique — JSON colour coding:**

The default output tends toward greyscale. Use JSON templates with colour values to get vibrant, realistic images.

**Process:**
1. Start with a base JSON template that includes colour parameters
2. Prompt Claude or another LLM to modify the JSON for your specific scene
3. Instruct it to preserve the colour coding from the original
4. Input modified JSON to Nano Banana Pro

**Prompting for realistic humans:**
- Specify lighting conditions (natural light, indoor, etc.)
- Include environment details
- Describe clothing and accessories
- Avoid artistic style descriptors
- Request "photorealistic" or "photograph" quality

**Quality check:** If the result looks like AI art or has that "AI sheen," regenerate. The video step amplifies any issues.

---

## Audio Generation

### MiniMax

**Website:** minimax.io (or via WaveSpeed.ai API)

**Pricing:** 
- Free tier: Limited credits
- Paid: ~$5/month for 120 minutes

**Setup:**
1. Create account
2. Navigate to Text to Speech
3. Choose voice method (library, design, or clone)

**Using pre-made voices:**
1. Browse voice library
2. Preview voices with sample text
3. Select voice
4. Paste your script
5. Generate

**Voice Design (create from description):**
1. Go to Voice Design
2. Describe the voice you want:
   - Age, gender
   - Accent
   - Tone (warm, professional, casual)
   - Speaking style (fast, deliberate, energetic)
3. MiniMax generates voice based on description
4. Preview and refine

**Voice Clone:**
1. Find reference audio (10+ seconds, clean audio)
2. Upload to Voice Clone
3. MiniMax recreates the voice
4. Test with your script

**Tips:**
- MiniMax voices sound "in the room" rather than "in the studio"
- This less-polished quality actually increases realism
- Don't over-process or try to make it too clean

---

### ElevenLabs v3

**Website:** elevenlabs.io

**Pricing:** 
- Free tier: Limited characters
- Paid: Starts ~$5/month, scales with usage

**Critical: What NOT to do:**
- Don't use default library voices (too generic)
- Never use voice changing feature (degrades quality)
- Don't expect good results without proper setup

**Voice Design method:**

Step 1: Create voice description using character image
```
Upload your AI character image to Gemini with this prompt:

"Describe a voice for this person. Include:
- Estimated age
- Vocal qualities (pitch, texture, resonance)
- Speaking style (pace, energy)
- Any accent or regional characteristics
- The voice should sound like it's being recorded in a normal room, not a professional studio
- Make it sound natural and conversational, not polished or broadcast-quality"
```

Step 2: Use the output in ElevenLabs
1. Go to Voice Design
2. Paste the voice description
3. Generate (creates 3 options)
4. Preview each with your actual script
5. Save the best one to your library

**Instant Voice Clone method:**

1. Find source audio:
   - YouTube videos
   - Podcasts
   - Any content with the voice quality you want
2. Extract 10-30 seconds of clean speech
3. Upload to ElevenLabs Instant Voice Clone
4. Clone is created and saved to library
5. Use for text-to-speech generation

**Settings for natural output:**
- Stability: Lower values = more expressive, higher = more consistent
- Clarity: Higher values = cleaner but can sound artificial
- Start with defaults, adjust based on output

---

### Qwen3-TTS

**What it is:** Open source text-to-speech model you can run locally.

**Setup:**
1. Requires local machine with decent GPU
2. Clone repository from GitHub/Hugging Face
3. Install dependencies
4. Download model weights
5. Run inference script

**Advantages:**
- Free (no API costs)
- Privacy (audio never leaves your machine)
- Unlimited generation

**Disadvantages:**
- Requires technical setup
- Quality slightly below MiniMax/ElevenLabs
- Need GPU for reasonable speed

**Best for:** High-volume generation, privacy-sensitive content, experimentation.

---

## Video Generation

### WaveSpeed.ai (Access Platform)

**What it is:** Platform providing API access to multiple AI video models at competitive prices.

**Models available:**
- InfiniteTalk
- MiniMax video models
- Various image models

**Setup:**
1. Create account at wavespeed.ai
2. Add credits
3. Navigate to desired model
4. Upload inputs and generate

**For talking head videos:**
1. Select InfiniteTalk model
2. Upload starting image
3. Upload audio file
4. Set parameters (length matches audio)
5. Generate
6. Download result

**Pricing:** Pay-per-generation, generally cheaper than direct API access.

---

### InfiniteTalk

**What it is:** Open source audio-driven portrait animation model. Best all-around for talking head videos.

**Access methods:**
- WaveSpeed.ai (easiest)
- Comfy Cloud
- RunningHub
- RunPod
- Self-hosted (requires significant GPU)

**Inputs required:**
- Starting image (portrait of character)
- Audio file (your generated speech)

**Output:** Video of character speaking with lip sync and natural head movement.

**Quality notes:**
- Works best with front-facing portraits
- Handles various angles but frontal is most reliable
- Audio quality directly impacts output quality

---

### VEED Fabric 1.0

**What it is:** Higher-quality talking head generation, commercial product.

**Website:** veed.io

**Advantages:**
- Higher quality output than InfiniteTalk
- More natural movement
- Commercial support

**Disadvantages:**
- More expensive
- Less flexible than open source options

**Best for:** High-stakes content where quality matters most (paid ads, key marketing).

---

### Sora 2 (Dynamic Video)

**What it is:** OpenAI's video generation model. Handles full scene generation with movement, not just talking heads.

**Website:** sora.chatgpt.com (or via ChatGPT Plus)

**Key feature — Storyboard:**
- Control video scene-by-scene
- Specify actions, movements, transitions
- Generate up to 25 seconds

**Process for dynamic UGC:**

1. Create starting frame (your character in initial pose/setting)
2. Upload to Sora 2
3. Write storyboard prompts for each scene segment
4. Generate

**Storyboard prompting tips:**
- Be specific about movement ("walks from left to right")
- Describe camera movements if needed
- Maintain character consistency across scenes
- Include timing guidance

**Best for:** Videos with movement, product demonstrations, scene transitions, anything beyond static talking head.

---

## Cloud Compute Options

For running open source models yourself:

### Comfy Cloud
- ComfyUI workflows in the cloud
- Good for image and video pipelines
- Pay per compute time

### RunningHub
- Similar to Comfy Cloud
- Various model support
- Chinese platform, competitive pricing

### Floyo
- AI video generation workflows
- Simplified interface

### RunPod
- Raw GPU rental
- Most flexible, most technical
- Best for custom setups

**Recommendation for beginners:** Start with WaveSpeed.ai. Move to cloud compute when you need more control or volume.

---

## Workflow Integration

**Typical workflow:**

```
1. [Google AI Studio] Generate character image with Nano Banana Pro
2. [Claude] Write and refine script
3. [ElevenLabs or MiniMax] Generate audio
4. [WaveSpeed.ai → InfiniteTalk] Generate video
5. [Video editor] Add music, captions, final polish
```

**For dynamic content, replace step 4:**
```
4. [Sora 2] Generate dynamic video with storyboard
```
