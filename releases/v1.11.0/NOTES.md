# CoBrowser v1.11.0

Organization owners can configure SAML 2.0 single sign-on for existing verified team members. Business and Enterprise include the feature by default. Start with optional SSO and test your provider in a private browser before requiring it for the team. Owners retain password access. Platform Admin authentication is unchanged.

See the [SAML setup guide](https://github.com/ascentictechnologies-pvt/Co_Browser#saml-single-sign-on) for the required signed assertion profile and recovery procedure.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.11.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.11.0.sh verify` and then `sudo bash cobrowser-offline-v1.11.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
