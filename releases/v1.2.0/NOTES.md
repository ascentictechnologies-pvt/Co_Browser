CoBrowser v1.2.0 introduces Free, Standard, Professional, Business and Enterprise. Prices are unset for paid tiers. Configure quotas, limits and feature access under Platform Admin → Plans & pricing. Use Organizations → Assign plan for manually granted access. Stripe remains test-only.

Free includes ten consented sessions per UTC month. Paid tiers default to unlimited monthly sessions. Existing trials and subscriptions are preserved. Before upgrading, check that existing custom plan names do not conflict with the five new names. Back up the installation before migration.

Managed Linux update: `sudo bash /opt/cobrowser-managed/manage update`.

For a disconnected host, verify cobrowser-offline-v1.2.0.sh against SHA256SUMS, run `bash cobrowser-offline-v1.2.0.sh verify`, then run `sudo bash cobrowser-offline-v1.2.0.sh update` or use fresh for a new install. Omit sudo on macOS. Windows requires a provisioned WSL 2 distribution. Host dependencies are separate. See the repository README for setup and supported capabilities.
