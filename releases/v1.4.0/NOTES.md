CoBrowser v1.4.0 adds organization session reports. Open Analytics to compare request volumes, consent rates, expirations, wait times and shared duration. Filter by agent and site, then export the breakdown as CSV or JSON. Downloads can contain staff email addresses.

Standard keeps monthly totals. Professional and Business include 7, 30 and 90 day comparisons. Enterprise adds custom dates and column selection. Platform Admin can adjust access in Plans & pricing. This release adds a database index and updates eligible plan features. Back up before upgrading.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.4.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.4.0.sh verify` and then `sudo bash cobrowser-offline-v1.4.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
