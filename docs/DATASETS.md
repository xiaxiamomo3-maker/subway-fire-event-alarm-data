# Subway Carriage Fire Event-Level Alarm Dataset

Local release candidate prepared on 2026-11-30 for *An Event-Level Fire Alarm Method for Continuous Video Monitoring in Subway Carriages*. **Metadata uploaded and verified in the [private GitHub repository](https://github.com/xiaxiamomo3-maker/subway-fire-event-alarm-data); media assets are uploading to an unpublished draft Release. Public availability has not started.**

本包由作者指定的图像/视频目录和既有标注结果仓库整理，准备公开图像和视频。GitHub仓库保存说明、标注、结果和校验清单；像素数据通过独立Release ZIP附件发布，不写入普通Git历史。

## Included media

| Split | Images | YOLO labels | Empty labels | Fire instances | Smoke instances |
|---|---:|---:|---:|---:|---:|
| train | 17,202 | 17,202 | 4,425 | 10,962 | 14,554 |
| val | 4,915 | 4,915 | 1,275 | 3,026 | 4,207 |
| test | 2,458 | 2,458 | 646 | 1,499 | 2,047 |

Image classes are `0: Fire`, `1: Smoke`. Original Train/Val/Test membership and original basenames are preserved. Empty labels are valid background images and are retained. Label rows were checked for five-column YOLO detection format, class IDs, and normalized coordinates. Media bytes were copied without transcoding or pixel edits.

The media payload also contains **54 MP4 videos** from the supplied source collection. A Windows shortcut and two regenerable `labels.cache` files are excluded. The original video inventory workbook is preserved in the local audit folder rather than automatically republished.

## Download and verify

1. Clone/download this metadata repository.
2. Download every ZIP listed in `manifest/RELEASE_ASSETS.csv` from the release when it is published. The release URL has not yet been assigned.
3. Verify each ZIP against its SHA256 in that CSV. Every ZIP is independent and below 2 GiB; these are not volumes of a split archive.
4. Extract all ZIPs into one media root, preserving the `images/`, `labels/`, and `videos/` paths. Copy `data.yaml` from this repository into that root.
5. Run `python scripts/verify_media.py --media-root <media_root>`; the script uses only the Python standard library. It validates all 49,204 media/label files against `manifest/MEDIA_MANIFEST.csv`.

After extraction, use the media root as the working directory for `data.yaml`; paths are relative. The detector and event replay implementation remain in the separate versioned code release, DOI `10.5281/zenodo.24268762`.

## Coverage of the article

The image split contains all 24,575 supplied images. The source video folder is a **partial video delivery**, not a complete collection of all paper evaluations. Only 18 of the 59 development videos match supplied MP4 basenames. Fifteen development hard negatives and 26 expanded negatives are not supplied here. The 11 frozen positive and 22 frozen negative video files are also absent from these two input sources. Their annotation/result tables are retained for traceability, not as evidence that those pixels are included.

`provenance/PAPER_VIDEO_COVERAGE.csv` and `MISSING_PAPER_VIDEOS.csv` list included/missing filenames. Matching by filename is explicitly marked; it does not independently prove source identity. `INCLUDED_VIDEO_MAPPING.csv` records comparison with the historical file-size metadata.

Current Table S18 retains **18 rectangular-pasting fire video results**, in `results/synthetic_fire_18_videos.csv`. Composited smoke, feathered-alpha variants and native-scale feathered controls are excluded from this release's reported synthetic cohort. The rectangular fire video originals are not in either supplied source; expected hashes are retained to identify recovered originals. No feathered file is substituted for a missing rectangular original.

MmodalFire original pixels are not among the supplied inputs and are not redistributed in this release. Only the author-derived cross-source scoring protocol and results are included; obtain third-party videos from their original source under their own terms.

## Files

- `annotations/`: development, frozen, and cross-source event/video protocols.
- `results/`: archived per-video and per-event results; frozen positives/negatives correspond to Tables S13/S14, cross-source events to S16, and 18 synthetic fire results to S18.
- `traces/`: archived formal-notification records, not complete frame-by-frame raw detections.
- `provenance/`: historical source manifests, current media mapping and exact-duplicate audit.
- `manifest/`: media checksums, release-asset checksums and repository-file checksums.
- `docs/`: dataset description, fields and publication instructions.

## Interpretation and licence

The original random image split is preserved. Source overlap with evaluation videos is not established source by source. Exact image duplicate audit found 93 groups, including 40 groups spanning splits; no images or labels were silently removed or reassigned. Read `provenance/EXACT_IMAGE_DUPLICATES.csv` before interpreting the split.

The author selected **CC BY-NC 4.0** for the supplied raw images and videos; see `LICENSE-MEDIA.txt`. The existing **CC BY 4.0** licence for author-owned labels, annotations, results and manifests is retained in `LICENSE`. These scopes are separate. Third-party rights remain governed by `LICENSE-THIRD-PARTY.md`.

Use `CITATION.cff` to cite the dataset candidate and cite the article/code and any third-party sources you use. No new DOI, GitHub URL, or publication status is asserted before actual upload.

## Exact duplicate and label audit

Of 93 exact-image duplicate groups, 89 have different normalized numeric YOLO annotation rows; 37 of these also span splits. This comparison ignores line order but does not apply a geometric tolerance or adjudicate which annotation is correct. Original images, labels and split membership are unchanged. See provenance/DUPLICATE_LABEL_CONSISTENCY.csv. These are observed dataset properties, not automatically corrected labels.
