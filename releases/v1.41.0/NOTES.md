CoBrowser v1.41.0 adds customer pilot management, issue resolution, owner acceptance and JSON reports. Existing registration, billing and TURN settings are preserved.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.41.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.41.0.sh verify` and then `sudo bash cobrowser-offline-v1.41.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
