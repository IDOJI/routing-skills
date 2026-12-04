---
name: youtube-download
description: Save an authorized video or audio rendition and verify the resulting media.
---

1. Resolve the requested URL, target format, quality and existing duplicate by source identity. Apply the current environment’s rights, transfer-size, network and destination rules.
2. For video, select the highest available video and audio meeting the requested constraints and mux them. For MP3, use the highest available source audio and convert once. Honor explicitly requested size, format or resolution.
3. Use available authorized renditions. Verify the final file opens, has the expected audio/video streams, duration and resolution, and matches the requested source. Report unavailable quality or a failed output explicitly.
