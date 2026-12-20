# CoBrowser v1.14.0

Support now sends ticket updates, first-response and resolution breach alerts and on-call email escalations. Verify SMTP and configure a monitored on-call mailbox in Platform Admin under Support & SLAs. Missing routes fall back to the Platform Admin address. The upgrade schedules outstanding deadlines for open cases, which can trigger email immediately.

See [Support notifications](https://github.com/ascentictechnologies-pvt/Co_Browser#support-notifications) for routing and retries. Staff scheduling and pager acknowledgement remain external.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.14.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.14.0.sh verify` and then `sudo bash cobrowser-offline-v1.14.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
