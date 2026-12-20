CoBrowser v1.5.0 adds one-to-one audio and video calls during active sharing. Either participant can invite, decline, mute, disable video or end the call. Device access requires acceptance and browser permissions. No recording is included.

The migration enables both call types on Professional, Business and Enterprise. Adjust permissions in Plans & pricing. Refresh both pages after upgrading. Direct WebRTC connections may expose peer network addresses and may fail across restricted networks. See the README for optional STUN and TURN settings.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.5.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.5.0.sh verify` and then `sudo bash cobrowser-offline-v1.5.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
