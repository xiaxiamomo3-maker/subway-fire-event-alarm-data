# Data dictionary

All CSV files are UTF-8 with a header row and LF line endings. Times are seconds unless the
column name says otherwise. Booleans are written as `True`/`False` in tables transcribed from the
manuscript and as `yes`/`no` in manifest tables; each file is internally consistent.

## annotations/

### development_59_videos.csv (59 rows)
| Column | Meaning |
|---|---|
| `video_id` | Study identifier: M### fire+smoke, F### fire, S### smoke, N## negative, HN### hard negative, EXTN### expanded negative |
| `filename` | Original filename in its collection |
| `collection` | `视频数据集` or `expanded_video_dataset` |
| `relative_path` | Path relative to the dataset root on the authors' storage |
| `label` | `positive` / `negative` |
| `source_group` | Source grouping label; groups sharing a prefix reuse source material |
| `lighting` | `NormalLight` / `LowLight` |
| `provenance_status` | `not_documented` where the source reference was never recorded |
| `redistribution` | Always `not_redistributed` |
| `reflection` | Whether specular reflection was noted (`no` / `unknown`) |
| `cfr_verified` | Constant-frame-rate verification result |

### development_10_events.csv (10 rows)
`video_id`, `event_id`, `start_s`, `end_s` — annotated event intervals in the development set.

### frozen_positive_11_events.csv (11 rows)
`video_id`, `filename`, `collection`, `relative_path`, `event_id`, `event_type`
(`fire` / `smoke` / `fire_smoke`), `start_s`, `end_s`, `scene_group`, `source_group`, `notes`,
`redistribution`.

### frozen_negative_22_videos.csv (22 rows)
`video_id`, `filename`, `collection`, `relative_path`, `label`, `duration_s`, `fps`, `frames`,
`source_relpath`, `redistribution`.

### crosssource_23_videos.csv (23 rows)
`video_id` (MMF_001–MMF_023), `raw_duration_s`, `frames`, `events`, `detected_events`,
`state_entries`, `external_notifications`, `regular_negative_hours`, `regular_false_alarms`,
`hard_negative_hours`, `hard_false_alarms`, `positive_extra_notifications`,
`excluded_or_unscored_notifications`.

### crosssource_22_events.csv (22 rows)
`video_id`, `event_id`, `short_id` (as printed in Table S16), `event_type`, `onset_s`,
`detected` (`Yes`/`No`), `delay_s`, `frames_eligible_candidate`,
`frames_positive_or_largearea`. Left-censored events are those with `onset_s = 0.0`.

### crosssource_scoring_intervals.csv (25 rows)
`video_id`, `interval_id`, `start_s`, `end_s`, `kind` (`regular_negative` / `hard_negative`),
`interference` (`none` / `not_specified`), `notes`, `reason`.

### crosssource_excluded_intervals.csv (35 rows)
`video_id`, `interval_id`, `start_s`, `end_s`, `reason`.

## results/

### frozen_positive_11_per_event.csv (11 rows) — Table S13
`event_id`, `scenario_source_group`, `event_type`, `onset_s`, `alarm_s`, `delay_s`.

### frozen_negative_22_per_video.csv (22 rows) — Table S14
`video_id`, `filename`, `duration_s`, `frames`, `internal_alarm_entries`,
`formal_false_alarms`, `first_notification_s`, `notification_times_s` (semicolon-separated).
Totals: 5 formal false alarms across 3 videos over 5.632 h, FAR 0.888 h⁻¹.

### development_rule_families.csv (6 rows) — Table S7
`family`, `variant`, `videos`, `positive_events`, `detected_events`, `event_recall`,
`recall_30s`, `recall_60s`, `delay_median_s`, `delay_p95_s`, `negative_videos`,
`negative_hours`, `state_entries`, `false_notifications`, `far_per_hour`.
Five rule families (F0 frame threshold, F1 consecutive frames, F2 window voting,
F3 EWMA, F4 EWMA+vote+consecutive) plus the proposed configuration.

### cctv_12ch_far.csv (7 rows)
`group`, `segments`, `hours`, `internal_alarm_entries`, `formal_false_alarms`,
`far_per_hour`, `ci95` (95% confidence interval, formatted `low～high`).

### synthetic_fire_18_videos.csv (18 rows) — Table S18
`video_id`, `event_type`, `source_group`, `eligible_candidate_frames`, `max_confidence`,
`detected` (1/0), `latency_s`, `risk_voting_frames`, `max_window_votes`, `max_risk`,
`joint_condition_frames`, `state_entries`, `formal_notifications`.
`eligible_candidate_frames` counts frames containing at least one candidate passing the
class-specific confidence and area limits; it is not the number of voting frames.

## traces/

JSONL, one record per frame at which an internal state transition occurred.
Fields: `video_id`, `frame`, `time_s`, `dominant_class`, `smoothed_risk`,
`global_smoke_active`, `moderate_escalation_active`.

- `frozen_positive_11_notifications.jsonl`
- `frozen_negative_22_notifications.jsonl`
- `crosssource_23_notifications.jsonl`

## provenance/

### video_collections.csv (204 rows)
`collection`, `role`, `filename`, `relative_path`, `bytes`, `width`, `height`, `fps`,
`nb_frames`, `duration_s`, `used_in_paper` (`yes`/`no`), `video_id`,
`ownership` (`author_owned` / `third_party`), `redistribution` (`not_redistributed` / `link_only`).

### synthetic_videos_expected_rectangular.csv (30 rows)
`video_id`, `event_type`, `source_group`, `expected_bytes`, `expected_sha256`, `duration_s`,
`frame_count`, `overlay_expected`, `current_F_bytes`, `current_F_sha256`, `current_F_matches`.
`current_F_*` records what is currently stored at the original path and whether it still matches
the file the paper was computed on.

### source_overlap_sampling_verified.csv (38 rows)
`video`, `label`, `sampling`, `frames_checked`, `min_hamming_distance` — sampled-frame
difference-hash distances between training images and evaluation videos. Recorded sampling
counts, not an exhaustive image-hashing run.

### negative22_source_mapping.csv (22 rows)
`display_id`, `video_id`, `source_filename`.

### f2g_smoke_duration_verified.csv (5 rows)
`hold_s`, `detected`, `false`, `neg_hours`, `recall_30s`, `recall_60s`, `archived_q50_s`,
`archived_p95_s`, `ordinary_median_s` — archived large-area smoke hold-duration perturbation.
