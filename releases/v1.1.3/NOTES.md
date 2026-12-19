CoBrowser v1.1.3 adds plan creation, editing, archiving and restoration under Platform Admin → Plans & pricing. Choose monthly or annual pricing, currency, seat limits and concurrent session limits. Changes govern future reservations and pairings. Stripe remains test-only.

Email verification and team invitations use single-use links that expire in 24 hours. Configure SMTP before registration. Complete any outstanding code-based invitations before upgrading.

For existing managed Linux installations run `sudo bash /opt/cobrowser-managed/manage update`. This version includes a database migration. Preserve the private backup.

For online setup use install.sh on Linux/macOS or install.ps1 on Windows with WSL 2. For offline setup compare the digest of cobrowser-offline-v1.1.3.sh with SHA256SUMS. Run `sudo bash cobrowser-offline-v1.1.3.sh fresh` or use update for existing installs. Omit sudo on macOS. Windows requires a prepared WSL 2 Linux distribution. The offline installer includes the application and migration. Host dependencies must already be installed. See README for prerequisites.
