# CoBrowser v1.16.0

Workspace signup and sign-in show format examples, identify invalid fields and focus the first error.

Configure up to five repeat email levels per organization in Platform Admin under Support & SLAs. Choose a fixed address or the active on-call shift for each delay. Acknowledgement stops repeats for one alert. Resolution stops them for the entire ticket.

Repeats are off until configured. Changes to levels cancel pending repeats for the organization. See [Repeat escalation](https://github.com/ascentictechnologies-pvt/Co_Browser#repeat-escalation) for setup and delivery details.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.16.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.16.0.sh verify` and then `sudo bash cobrowser-offline-v1.16.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
