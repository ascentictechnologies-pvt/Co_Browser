CoBrowser v1.3.0 adds two-way freehand drawing, highlighting, arrows, rectangles and ellipses. Choose five colors and three stroke widths. Undo and redo affect your own marks. Clearing removes both participants’ drawings. Customer drawing revokes remote control.

The existing annotation permission controls drawing. Marks last only for the current stream, with up to 64 retained in memory. No database schema change is required. Refresh both pages after upgrading to load the new SDK and console.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.3.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.3.0.sh verify` and then `sudo bash cobrowser-offline-v1.3.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
