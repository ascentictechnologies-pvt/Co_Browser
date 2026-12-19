CoBrowser v1.1.2 adds a single-file offline application installer and builds from a tagged source checkout.

For online installations use install.sh on Linux/macOS or install.ps1 on Windows with WSL 2. Existing managed Linux installations can run `sudo bash /opt/cobrowser-managed/manage update`.

For offline installation verify cobrowser-offline-v1.1.2.sh against SHA256SUMS, then run `sudo bash cobrowser-offline-v1.1.2.sh fresh` or replace fresh with update. Omit sudo on macOS. On Windows run inside a provisioned WSL 2 Linux distribution. The offline file includes the application, not operating system packages. Prepare Python 3.9+, ASP.NET Core 10, PostgreSQL 14+ with pgcrypto, Redis/Valkey, OpenSSL and TLS files before disconnecting. See the repository README for prerequisites.
