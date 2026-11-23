# Forklift explainer — AI support illustrations

- Images generated with the OpenAI Images API using `gpt-image-2`, medium quality, 2048×1152 PNG.
- The generated images are unbranded, contain no embedded text, and are marked on-screen as「AI 生成示意圖」.
- Five unique concepts: seesaw/fulcrum, opposing moments, the three-point stability triangle, center-of-gravity projection outside the triangle, and hydraulic lift.
- The center-of-gravity illustration uses `04_center_of_gravity_limit-v2.png`; the first draft did not place the projection outside the triangle.
- `imagegen_jobs.jsonl` stores the generation prompts. `overlay_filtergraph_layout.txt` stores the final illustration sizes, animation and timing.

## Timeline

| Time | Illustration |
|---|---|
| 3.986–7.200 s | Forklift as a seesaw, front axle as fulcrum |
| 10.566–14.866 s | Opposing load and counterweight moments |
| 20.428–23.766 s | Three-point stability triangle, top view |
| 27.549–33.599 s | Center-of-gravity projection beyond the triangle |
| 33.706–36.456 s | Hydraulic lift mechanism |
| 38.842–41.842 s | Return to the opposing-moments illustration for the closing line |

## Final delivery

- Video: `forklift_explainer_ai_images_enlarged_final.mp4` (1920×1080, 30 fps, 42.4 s).
- Audio wording:「長出輪子」(zhǎng chū) and「有多少重量」(zhòng liàng); original on-screen script text retained.
- Layout: illustrations are 480×270 with scene-specific positions; explanation cards are scaled to 94%, and the rollover list is smaller and shifted right.
- `forklift_explainer_ai_images_enlarged_final.check.json` records passing audio/video length, black-frame, loudness and peak checks.
- `review/enlarged-final-v2-1.png` and `review/enlarged-final-v2-2.png` are the final visual contact sheets.
- Original source `cut_lecture-tech/output.mp4` remains unchanged.
