# CoBrowser v1.12.0

Deploy a dedicated instance on an existing private-cloud VM or on-premises server. Both profiles accept private IPv4 client networks, reserve one organization for the configured owner, and preserve the deployment settings through upgrades. Enterprise includes both features by default.

Use the new private-cloud or on-premises action only on a fresh host. Existing shared installations keep their current hosting mode on update. The Android and iOS SDKs support an explicit HTTPS origin. See the [dedicated deployment guide](https://github.com/ascentictechnologies-pvt/Co_Browser#dedicated-deployments).

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.12.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.12.0.sh verify` and then `sudo bash cobrowser-offline-v1.12.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
