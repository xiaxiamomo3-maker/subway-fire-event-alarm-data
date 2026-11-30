# Prepared release 0.2.0

This candidate includes the metadata repository and independently downloadable media assets listed in manifest/RELEASE_ASSETS.csv. The actual release is not yet published.

- 24,575 images with paired YOLO labels, preserving Train 17,202 / Val 4,915 / Test 2,458.
- 54 original supplied MP4 videos. File checksums and paper-role mapping are provided.
- Raw images/videos: CC BY-NC 4.0. Labels, annotations, result tables and manifests: CC BY 4.0.
- Synthetic Table S18: 18 rectangular-pasting fire results only; associated original composite videos are not supplied. No feathered or composited-smoke cohort is included.
- This is not the complete pixel collection for every video experiment in the paper; missing-development and frozen-video filenames are explicitly listed.

All ZIP files are independent archives. Verify SHA256, extract them into a shared media root, then run scripts/verify_media.py. Cite CITATION.cff and the original third-party datasets actually used.

## Exact duplicate and label audit

Of 93 exact-image duplicate groups, 89 have different normalized numeric YOLO annotation rows; 37 of these also span splits. This comparison ignores line order but does not apply a geometric tolerance or adjudicate which annotation is correct. Original images, labels and split membership are unchanged. See provenance/DUPLICATE_LABEL_CONSISTENCY.csv. These are observed dataset properties, not automatically corrected labels.
