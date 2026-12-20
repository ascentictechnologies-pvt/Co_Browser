CoBrowser v1.8.0 adds custom organization branding and white labelling. Set a name, logo, color and support button text under Branding. Publish the theme to the support widget and workspace and share the branded login link. The fixed SDK address remains unchanged.

Professional starts with custom branding. Business and Enterprise can also hide attribution. No changes are visible to visitors until the organization publishes a theme. Shared domains, mail sender and technical identifiers remain unchanged. Back up before upgrading and reload open tabs afterwards.

Existing managed Linux servers can run `sudo bash /opt/cobrowser-managed/manage update`. For offline upgrades compare cobrowser-offline-v1.8.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.8.0.sh verify` and then `sudo bash cobrowser-offline-v1.8.0.sh update`. Use fresh for new installations. Omit sudo on macOS. Windows requires provisioned WSL 2. Install the host prerequisites from the README before disconnecting.
