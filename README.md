# CoBrowser for Linux

[Download the latest version](https://github.com/ascentictechnologies-pvt/Co_Browser/releases/latest) from GitHub Releases. Choose the **cobrowser-linux** archive and its matching SHA-256 file. GitHub's automatic source archives contain distribution metadata only.

## Installation

The initial package targets a dedicated Debian or Ubuntu server, systemd 252+, ASP.NET Core 10, PostgreSQL 16, Redis and Nginx. It is configured for the Ascentic Technologies hostname and network. Review the included README and installer before using it on any host. No Docker or Azure subscription is required.

Download both assets into the same directory, then verify and extract them.

```sh
sha256sum -c cobrowser-linux-v1.0.0.tar.gz.sha256
tar -xzf cobrowser-linux-v1.0.0.tar.gz
cd cobrowser-linux-v1.0.0
sha256sum -c SHA256SUMS --quiet
less README.md
```

## Versioning

Matching vMAJOR.MINOR.PATCH tags identify the source and distribution. Each version has its own release record and checksum. The SDK compatibility URL is versioned separately.
