# CoBrowser v1.17.0

Collect business details during signup and manage optional email and phone marketing permissions. Owners can withdraw consent in Company profile. Platform Admin can search verified customer details, filter by location, industry or consent, and export CSV. Existing tenants have no marketing permissions by default.

See [Customer directory and marketing preferences](https://github.com/ascentictechnologies-pvt/Co_Browser#customer-directory-and-marketing-preferences). Phone numbers are self-reported. No campaign messages are sent by this release.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.17.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.17.0.sh verify` and then `sudo bash cobrowser-offline-v1.17.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
