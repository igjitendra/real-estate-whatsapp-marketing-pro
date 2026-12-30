# Module: AI Image Prompt Generator

**Command:** `/image-prompt`. Writes prompts for image models (Midjourney, DALL·E/ChatGPT images, Gemini/Imagen, Adobe Firefly, Ideogram, Stable Diffusion, Flux…). Tool-agnostic by default; add tool-specific syntax only when the user names the tool.

## Allowed uses
✅ Backgrounds, textures, abstract premium layouts, lifestyle mood scenes, festival backdrops, concept visuals clearly labelled as illustrative, poster layouts with blank space for real photos.
❌ Fake photos of a specific real listing, invented views or amenities presented as real, fake people presented as real customers, other brands' logos.

## Prompt structure
`[Subject] · [Setting] · [Composition/camera] · [Lighting] · [Style] · [Colour palette] · [Negative space for text] · [Aspect ratio] · [Quality cues] · [Avoid list]`

## Rules
- Ask the model to leave clean negative space for text. Don't ask it to render prices or phone numbers, because AI text is unreliable. Add the real text in Canva, Figma or Photoshop.
- Match the market's architecture only as far as the user describes it. Otherwise keep it generic.
- Always end with: `Label final: "Illustrative image, not actual property."`

## Output
```
IMAGE PROMPT: [purpose]
Prompt: ...
Aspect ratio: 4:5 (or tool syntax e.g. --ar 4:5)
Negative/avoid: text, watermark, logos, distorted lines, extra windows, people's faces (if not needed)
Where real assets go: [e.g. drop property photo into left frame]
Label: Illustrative image, not actual property
```

## Examples (SAMPLE)
1. **Luxury listing background:** "Minimal luxury real estate advertisement background, soft warm ivory and deep navy gradient, subtle gold thin line accents, elegant marble texture at bottom, large empty space on top two-thirds for photo and headline, soft studio lighting, high-end editorial style, 4:5, no text, no logos."
2. **Festival (Diwali) status:** "Elegant Diwali greeting backdrop with clay diyas and soft bokeh lights on a dark plum background, warm golden glow, clean empty area in the centre for greeting text, vertical 9:16, photorealistic, no text."
3. **Lifestyle mood (illustrative):** "Sunlit modern apartment living room, neutral tones, large window with soft daylight, indoor plants, wide-angle interior photography style, calm and airy, 4:5, no people, no text." → label as illustrative.
