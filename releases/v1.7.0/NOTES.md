CoBrowser v1.7.0 adds HubSpot contact notes, Pipedrive person notes, read-only session and usage APIs and signed webhooks for completed shares. Organization administrators can configure credentials and check delivery status in Integrations. No external connection is activated until configured.

Platform Admin can edit the three permissions independently in Plans & pricing. The migration enables them on Professional, Business and Enterprise. Back up the database and deployment keys before upgrading. See the README for REST examples and webhook verification.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.7.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.7.0.sh verify` and then `sudo bash cobrowser-offline-v1.7.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
