# GitHub publication instructions

This metadata folder was uploaded to the private repository https://github.com/xiaxiamomo3-maker/subway-fire-event-alarm-data on 2026-11-30. All 48 uploaded files matched local Git blob hashes before the upload-status update. A draft Release has been saved; the 21 ZIP assets and SHA256SUMS.txt are uploading. Media upload completion and public availability are not yet verified. No copied .git history or credentials are included.

1. Raw images/videos use the author-confirmed CC BY-NC 4.0 terms in LICENSE-MEDIA.txt; retain the separate CC BY 4.0 metadata terms and third-party notices.
2. Create/select the intended GitHub repository. Initialise Git in this metadata folder and commit its files using the author's chosen Git identity. No account, token or remote URL is embedded here.
3. Push the metadata repository. Keep images, videos and ZIPs out of ordinary Git history.
4. Create a version tag and GitHub Release. Upload the independently extractable ZIPs from the sibling 03_Release下载包 directory plus its SHA256SUMS.txt.
5. Set the actual release URL in README and release notes after publication. Preserve asset filenames and checksums.
6. Download at least one uploaded asset and verify its checksum before announcing availability. Update the article data-availability statement only after the release is accessible.

GitHub's ordinary Git limit is 100 MiB per file, and the documentation for releases requires each asset to be under 2 GiB. This candidate uses ZIPs below that limit.

Official references checked on 2026-11-30:
- https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
- https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases

Local verification: python scripts/verify_manifest.py
Media verification: python scripts/verify_media.py --media-root <extracted_media_root>
