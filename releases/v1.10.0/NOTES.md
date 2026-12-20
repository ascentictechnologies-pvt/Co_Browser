# CoBrowser v1.10.0

Invite up to three same-organization teammates into a web session. Each invitation is single-use and expires after two minutes. Customers approve each person before sharing. The customer or primary agent can remove teammates at any time. Teammates see the masked page and can join group chat when enabled. Control, annotations, calls and recording remain with the original pair. Native sessions remain one-to-one.

Business and Enterprise include multiple participants by default. Update the customer web SDK and reload open pages. See the [participant guide](https://github.com/ascentictechnologies-pvt/Co_Browser#multiple-participants).

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.10.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.10.0.sh verify` and then `sudo bash cobrowser-offline-v1.10.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
