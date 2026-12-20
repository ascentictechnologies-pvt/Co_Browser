# CoBrowser v1.15.0

Configure recurring weekly UTC shifts in Platform Admin under Support & SLAs. Existing on-call routing remains active during gaps. Track individual acknowledgements for P1 tickets, manual escalations and missed deadlines. Acknowledging leaves SLA clocks unchanged.

See [Shift and acknowledgement setup](https://github.com/ascentictechnologies-pvt/Co_Browser#weekly-on-call-shifts-and-acknowledgements). Email recipients need Platform Admin access to acknowledge in the console. This release does not automatically re-page unanswered alerts.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.15.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.15.0.sh verify` and then `sudo bash cobrowser-offline-v1.15.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
