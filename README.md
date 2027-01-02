# CoBrowser v1.43.0 installer

Run one command in an interactive terminal. The launchers fetch a pinned application archive, verify SHA-256 and start the installation manager. Inspect the release files before granting administrator access. Internet access and a working trust store are required. The existing Linux v1.0.0 layout uses a different database, service and proxy. This installer refuses to overwrite it. Plan a separate, tested migration for legacy data.

### Linux

Use a dedicated x64 or arm64 host running systemd. The installer targets Debian 12+, Ubuntu 22.04+ and recent Fedora releases with Python 3.9+ and PostgreSQL 14+ available. Start with Bash, curl and sudo, or omit sudo when already root.

```bash
sudo bash -c "$(curl -fsSL https://github.com/ascentictechnologies-pvt/Co_Browser/releases/download/v1.43.0/install.sh)"
```

### macOS

Use a signed-in desktop account. Homebrew and the Apple command line tools may require interaction. The app runs as a launch agent while the user is signed in.

```bash
bash -c "$(curl -fsSL https://github.com/ascentictechnologies-pvt/Co_Browser/releases/download/v1.43.0/install.sh)"
```

### Windows

Run PowerShell as Administrator on Windows 11 with WSL 2 support. This uses Ubuntu 24.04 and systemd inside WSL. It is not a Windows service. WSL may require virtualization, a reboot and running the command again. Use a reachable WSL address or mirrored networking. Verify Windows firewall settings, forwarding and WSL lifecycle before relying on unattended hosting.

```powershell
Invoke-Expression (Invoke-RestMethod https://github.com/ascentictechnologies-pvt/Co_Browser/releases/download/v1.43.0/install.ps1)
```

### Offline installation

Download [cobrowser-offline-v1.43.0.sh](https://github.com/ascentictechnologies-pvt/Co_Browser/releases/download/v1.43.0/cobrowser-offline-v1.43.0.sh)
and SHA256SUMS on a connected machine. Compare the file digest with the release
before running it. Transfer the script to the target host. The application and
manager are embedded. Prepare Python 3.9+, ASP.NET Core 10, PostgreSQL 14+ with
pgcrypto and client tools, Redis or Valkey, OpenSSL and TLS files beforehand.
Linux requires systemd and useradd. macOS needs Homebrew. Windows needs an
already provisioned systemd-enabled WSL 2 distribution. Run inside that distribution.

```bash
bash cobrowser-offline-v1.43.0.sh verify
sudo bash cobrowser-offline-v1.43.0.sh fresh
```

Omit sudo on macOS. Use `update` for an active installation. Run the offline
script again for offline repair or resume. The installed management command
uses GitHub for downloads. External email and payment services still require connectivity.

### First installation

1. Choose **Fresh**. Review package changes. The installer checks for the ASP.NET Core 10 runtime, PostgreSQL tools, Redis or Valkey and OpenSSL. It uses apt, dnf or Homebrew and Microsoft runtime downloads. OS package installation can start default services. Check the host afterwards. The app runs its own PostgreSQL and cache on loopback ports 15493 and 16493.
2. Enter the DNS name, local bind address and HTTPS port. The defaults are cobrowser.ascentictechnologies.com, 192.168.1.15 and 443. On Linux, choose the existing Nginx listener when offered. Otherwise the app terminates TLS directly on an unused port. No Docker is required. Keep the public name and port stable for integrations. Configure DNS and public routing separately.
3. For direct HTTPS, supply the host paths to a trusted certificate chain and matching unencrypted PEM key. Setup copies them into protected storage. Use TEST for a temporary 30-day certificate for internal checks only. Public browsers may reject it. Use **Certificate** to replace it and after renewals.
4. Enter the Platform Admin email and confirm a unique password of 15–256 characters. Supply optional SMTP settings for STARTTLS or implicit TLS. Confirm the install. The manager initializes storage, runs migrations, starts services and checks HTTPS, dependencies and the stable SDK. It prints links and saves a report without passwords. The report lists the installer email, which may differ after an account change.
5. Visit the Platform Admin URL. Send a test and verify inbox receipt in Email settings. SMTP settings saved in the UI take precedence. Use My account for email changes. Test the public domain from an external device. Verify backups and ownership before using **Registration** to open onboarding. Live billing is disabled.

### Shared Nginx on Linux

For the Ascentic server keep port 443, accept **Use existing Nginx for HTTPS** and use the free private loopback port 15291. The existing Nginx service keeps its TLS listener. The installer reads the active configuration, checks hostname, expiration and key pairing, and references the matching certificate directly. If necessary, supply absolute PEM paths. Renew certificates through the existing Nginx process. Back them up separately.

CoBrowser binds only to 127.0.0.1 in this mode. Its HTTPS URL and /sdk/v1/session.js stay fixed. A separate zz-cobrowser-managed.conf routes only the new hostname, including WebSockets. The installer checks configuration before reload and reverts its file on activation failure. It refuses to overwrite another exact host or a manually edited managed site. Standard systemd nginx.service, an existing SSL listener and an active sites-enabled/* or conf.d/*.conf include are required. Custom listener layouts may require manual setup. Review other virtual hosts after reload.

If v1.1.0 stopped at the port prompt before saving state, run the new launcher and choose Fresh. After settings are saved, use Resume. An active direct installation retains its current hosting mode during Update.

### Maintenance

Run `sudo bash /opt/cobrowser-managed/manage` on Linux or WSL, or `bash ~/.cobrowser/manage` on macOS. Rerunning the launcher also works. A named action such as `status` can be passed to the local manager.

| Action | Effect |
| --- | --- |
| Fresh | Creates a new installation. Refuses existing saved state. |
| Resume | Reuses saved configuration and database. Before settings are saved, choose Fresh again. |
| Update | Checks the latest stable release, prompts before upgrade, backs up an active managed installation and verifies the new package before stopping. |
| Repair | Downloads and reinstalls the current managed version, preserving state. |
| Status | Prints the report and checks HTTPS readiness and SDK bytes. |
| Backup | Creates an encrypted manual archive. Use backups to list files, schedule to enable daily copies and rehearse to test a restore. |
| Restart / Stop | Restarts the stack or stops it until restart or the next boot or login. |
| Admin | Replaces the single admin account and restarts the stack. Use only for recovery. |
| Pilot | Shared hosts only. Limit new owners to 1–10 workspace and email pairs for 1–30 days. Restarts the managed service. |
| SMTP / Certificate / Registration | Updates installation settings and restarts services. |
| Uninstall | Requires typing UNINSTALL. Removes the service and application releases. Keeps data, manager, account, packages, secrets and backups for Resume. |

Protect state.json, runtime.json, keys, backups and data. The local state includes service passwords. Keep encrypted copies off the server. Backups are logical dumps for recovery by an administrator. Test restoration on an isolated host. There is no automatic database downgrade or rollback. Maintenance interrupts sessions. Use the same PostgreSQL major version during upgrades.

### Validation scope

Local checks exercised isolated macOS processes with a test certificate, PostgreSQL, Redis, ASP.NET Core and shared Nginx. Tests checked the other site during and after installation, certificate detection, conflicting host rejection, login and SDK delivery. Desktop startup, platform package managers, Windows WSL provisioning, a real upgrade between distinct managed releases and external networking need host-specific validation. This is a single-host deployment. No support is claimed for mobile OSes, native Windows hosting, unsupported Unix variants or 32-bit systems.

### Shared drawing

After customer consent, either participant can select **Draw** on plans with annotations enabled.
Choose a pen, highlighter, arrow, rectangle or ellipse. Pick a color and stroke width,
then drag on public content. Use **Done** or Escape to exit drawing. **Undo** and
**Redo** affect your own marks. **Clear drawings** removes both participants’ marks.
Starting a drawing as the customer revokes active remote control. Grant control
again only when ready. End sharing remains available while drawing.

Drawings are transient. The most recent 64 marks remain during the current stream.
Reconnection, resync, navigation to another document or ending the session clears
the overlay. Reload both pages after upgrading to load the updated console and SDK.
No integration URL change is needed for the managed SDK.

### Phase 16 subscription controls

| Plan | Monthly sessions | Seats | Concurrent | Audit access |
|---|---:|---:|---:|---|
| Free | 10 | 1 | 1 | None |
| Standard | Unlimited | 5 | 2 | None |
| Professional | Unlimited | 15 | 6 | 30 days |
| Business | Unlimited | 50 | 20 | Full |
| Enterprise | Unlimited | 100 | 40 | Full |

Paid prices start unset. Website sharing, explicit consent and masking are mandatory.
Cursor sharing and chat start enabled. Standard and higher include shared drawing, highlighting,
laser guidance, remote control, form assistance and basic session analytics.
Professional and higher include delegated roles. Future capabilities listed as
coming soon cannot be enabled. Audit access never disables event collection.

**Plans & pricing → Edit** controls monthly quotas and each supported feature.
A blank monthly quota means unlimited. Count each session on first consent within
the UTC calendar month. Requests, declines and reconnections do not add usage.
Changing plans preserves usage. Earlier consents in the same month count. Existing
subscriptions retain their plan names, limits and tools. When upgrading from a version before v1.2.0, check that custom plan names do not conflict with the five new names.

New workspaces begin with the existing trial. An owner can choose Free under
Billing. This ends the trial. In **Organizations → Assign plan**, Platform Admin
can assign a plan immediately without collecting payment. Enter the last UTC
day of access for paid tiers. Free has no expiry. Accounts linked to Stripe must
use Stripe subscription management. See the billing setup below.

### Custom branding and white labelling

Open **Platform Admin → Plans & pricing → Edit → Branding access**. Professional starts with custom branding and visible CoBrowser attribution. Business and Enterprise also allow the organization to remove the attribution. Free and Standard keep the default appearance. No logo or organization name is published automatically.

Under **Organization admin → Branding**, enter the public display name, support button text and brand color. Optional PNG logos can be up to 1 MiB and 2048 × 2048 pixels. The editor fits the image into a 96 × 96 square and limits the published PNG to 32 KiB. Preview the result, optionally select **Hide CoBrowser attribution**, then choose **Publish branding**. Copy the branded sign-in link for team members. It uses the existing installation domain with the workspace ID prefilled. This ID and all branding fields are public. Never put secrets in these fields.

The widget loads the theme with the site key on page load. On verified sites, published settings override the snippet color and label. Reload open pages to refresh them. Existing installations using the fixed SDK URL need no tag changes. Pinned or self-hosted older SDKs need updating. If branding is unavailable the snippet settings remain usable. A restrictive image policy may block inline PNG logos. Consent and masking are unchanged.

The branded sign-in page, team workspace, customer viewer header, team invitations and tenant ID reminders use the organization identity. **Restore defaults** deletes the saved theme. A downgrade suspends unsupported settings and restores attribution as appropriate. Saved settings can reappear after upgrading. The shared product login, platform administration, initial signup, mail sender address, technical identifiers, SDK URL and API domain remain platform-managed. No custom DNS, certificates or sender domains are provisioned.

### CRM, REST API and webhooks

Owners and authorized organization admins open **Integrations**. Platform Admin can enable each feature separately under **Plans & pricing**. Professional, Business and Enterprise start with all three. Saving or disconnecting a provider clears its queue and delivery history. Already dispatched requests may still arrive. Access requires an active subscription.

**CRM notes**

Save a HubSpot private app access token with permission to create notes on contacts, or a Pipedrive company subdomain and API token with permission to add notes to people. For example, enter `acme` for `acme.pipedrive.com`. Saving stores credentials encrypted with a key derived from the deployment mail key. Protect that key and database backups. Credentials are checked by the vendor on delivery. Select a completed share and confirm the numeric contact or person ID. The note includes the session ID and UTC start and end of sharing. Verify the recipient before sending. Use the delivery list to check results.

**Server REST API**

Create a key and copy it once into your server secret store. Rotation or disconnection invalidates the old key. There is one active key per organization. Never use it in a browser snippet. For a shell with COBROWSER_KEY already set, run

```bash
curl --fail --silent --show-error -H "X-CoBrowser-Key: $COBROWSER_KEY" https://cobrowser.ascentictechnologies.com/v1/external/sessions
```

| GET path | JSON result |
| --- | --- |
| `/v1/external/sessions?offset=0` | Up to 50 consented sessions, newest requests first. Increase offset by 50 to continue. |
| `/v1/external/sessions/{id}` | One object containing id, siteId, consentedAt, endedAt and state. Active sessions have null endedAt. |
| `/v1/external/usage` | Current UTC month start (from), consented count and concurrent reservations. |

Responses use 401 for missing or invalid keys, 403 for disabled access, 404 for unavailable sessions and 429 above 120 authenticated requests per organization per UTC minute.

**Webhook receiver**

Register one HTTPS endpoint on port 443 with public IPv4 DNS, no redirects, query string or embedded credentials. Store the signing secret shown once. A completed share queues a JSON POST containing `id`, `type` (`session.ended`) and `session` with sessionId, siteId, consentedAt and endedAt. No recordings, page content, customer secrets or chat are included. The X-CoBrowser-Event header contains the event ID.

Before processing, check X-CoBrowser-Timestamp (Unix seconds) within five minutes of your clock. Compute HMAC-SHA256 using the displayed secret as UTF-8 text over the timestamp, a literal period and the raw request body. Compare X-CoBrowser-Signature with `v1=` plus the lowercase hex digest using a constant-time comparison. Deduplicate by event ID. Return a 2xx response promptly after durable acceptance. Requests time out after eight seconds. Webhook network failures, HTTP 408, 429 and 5xx retry up to five total attempts with increasing delays. CRM retries automatically only on 429. Check unconfirmed notes before manually retrying. The console shows the latest 25 deliveries.

### Session recording and retention

In Platform Admin, open **Plans & pricing → Edit → Recording retention (days)**. Zero disables recording. Set 1–3650 days to enable it. Defaults are 30 days for Professional, 90 for Business and 365 for Enterprise. Free, Standard and legacy plans start disabled. Plan edits affect new recordings. Expiry is fixed when the customer accepts. Access requires an active recording plan.

During a live share choose **Request recording**. The customer has 30 seconds to allow or decline. Acceptance starts a fresh masked snapshot and resets calls, annotations and control. Start a call afterwards if needed. Both participants can stop recording without ending the share. A reconnect or resync ends recording. Each clip stops at 16 MiB compressed or 20,000 chunks. Recording covers the masked page stream, excluding calls, chat, cursors and drawing. Review masking on each site before use. Unmasked text can contain personal data.

Organization owners and authorized admins can open **Recordings** to play, pause, restart or permanently delete a clip. Replay shortens idle gaps to three seconds. Refresh for the latest frames. This is browser replay, not a video download. Recording data uses the managed PostgreSQL database. Protect the database volume and backups, monitor storage and apply a separate backup retention policy. The API blocks expired recordings immediately. Cleanup runs on startup and every five minutes. Deletion does not modify historical backups.

### Audio and video calls

During an active share either person can select **Audio call** or **Video call**. The recipient can accept or decline. Both browsers need microphone permission for audio, plus camera permission for video. Use HTTPS and allow the required devices in the host site's Permissions Policy. Use **End call** to release devices and keep sharing. Muting or switching off the camera pauses transmission while retaining the device. Reconnecting requires a new call. No call recording is included.

Professional, Business and Enterprise start with both options enabled. Platform Admin can change either in **Plans & pricing**. Video calls include sound. Audio calling controls standalone voice calls.

WebRTC uses direct peer connections by default. Peers may see each other's network addresses. For different networks or restrictive firewalls configure your own ICE services. Supply CB_STUN_URL and, for relay access, CB_TURN_URL and CB_TURN_SECRET in the API service environment. Managed Linux installations can use a protected systemd EnvironmentFile in a cobrowser-managed service override. Reload systemd and restart the service after changing settings. Use a TURN server configured for shared-secret REST authentication. Only temporary credentials reach participants. Supply CB_TURN_TCP_URL for an additional TCP transport using the same secret.

### Dedicated Linux relay

On a systemd host with coturn installed, keep the distribution's default coturn service disabled and check that port 3478 is free. Offline hosts must provision the coturn package and dependencies before disconnecting. Forward TCP and UDP 3478 and UDP 49160–49259 without port translation. Permit only these additional ports on the relay host. A NAT gateway needs reflection for two allocations on the same public relay. Keep Nginx on its existing ports.

On shared servers leave the existing relay unchanged. The optional `enable-shared` profile uses TCP and UDP 3480 and UDP 30000–30099 instead. Confirm non-overlapping router and allocation ranges before enabling either profile. Upgrading does not enable TURN.

For a dedicated host run `sudo python3 -I /opt/cobrowser-managed/v1.43.0/turn.py enable LOCAL_IPV4 PUBLIC_IPV4` with actual addresses. This restarts CoBrowser. Use a maintenance window. The dedicated service uses a generated shared key in /etc/cobrowser-turn, short-lived credentials, IPv4 peer restrictions and allocation and bandwidth limits. Store this directory separately if required for recovery. The service offers UDP and TCP carriage of WebRTC media, without TURN over TLS. Browser ICE can still prefer direct connections.

Check `systemctl status cobrowser-turn` and run the public relay test. To rotate keys or remove the relay, run the same script with `disable` as its sole argument. This deletes generated credentials and restarts CoBrowser. Enable again for fresh keys. Close forwarded ports when retiring the service.

### Session reports

Organization owners and admins open **Analytics**. Standard shows current UTC month usage. Professional and Business also include 7, 30 and 90 day reports. Enterprise adds inclusive custom periods up to 366 days and column selection. Adjust these defaults in **Plans & pricing → Edit → Session analytics**. Free starts without analytics. The v1.4.0 migration preserves disabled analytics and legacy plan settings.

Filter by agent or site origin and group by day, agent or origin. CSV and JSON contain the filtered totals, previous period totals and current breakdown. Protect downloads as staff data. CSV prefixes potentially executable text with an apostrophe. Reports use session creation dates, including requests that never reached consent. Billing counts by consent date. The preceding period has the same number of calendar days and may include more hours if today is selected. Shared duration includes reconnect time. A missing average means no qualifying sessions.

Choose a shorter range if the current and previous periods together exceed 20,000 day, agent and origin combinations. Reports use retained sessions only.

### Plans and email links

Sign in to Platform Admin and select **Plans & pricing**. Select **Create plan**,
enter a unique name, a monthly or yearly price, currency, seat limit and concurrent
session limit. Choose **Save plan**. Use **Edit** to change limits or listed
pricing. The name and a linked Stripe price ID remain fixed to preserve billing
history. **Archive** removes a plan from new purchases. **Restore** lists it again.

Existing trials retain their expiration dates. Lower limits block new reservations
or pairings over the limit without terminating sessions. Pending invitations
reserve seats. Catalog prices do not modify Stripe charges. Checkout requires
a configured Stripe environment and a matching recurring price ID. Live payments
are disabled by default. Without Stripe, plans can be managed and displayed but cannot be purchased.

Set up **Email settings** before opening signups. New verification and invitation
emails include a tenant ID and a single-use link valid for 24 hours. Recipients
follow the link and submit their password. Opening the URL alone never redeems it.

### Dedicated support and SLAs

Enterprise includes dedicated support by default. Platform Admin can enable or disable it on other plans in **Plans & pricing**. Setting up support does not hire a support team. Assign staff and agree targets with each organization before promising coverage.

1. In **Platform Admin → Support & SLAs**, select an organization and open **Support contact and SLA targets**. Enter a contact name, email and two targets per priority in minutes. Save the SLA. Set On-call email to a monitored rotation address. Only Platform Admin sees this field. Tickets and replies are managed in the application.
2. Active eligible organization owners and administrators open **Organization admin → Dedicated support** to see the contact, submit a ticket, reply or escalate. Omit passwords, payment data and personal customer information. Ticket text is visible to authorized organization administrators and Platform Admin.
3. Platform Admin can filter the queue, select a ticket, change its assignee, reply, escalate or resolve with a message. Assignment records a name and grants no access. Resolved tickets retain their history. Open a new ticket for follow-up. When entitlement ends, Platform Admin retains access to the existing cases.

| Priority | First response | Resolution |
| --- | --- | --- |
| P1 Critical | 15 minutes | 4 hours |
| P2 High | 1 hour | 8 hours |
| P3 Normal | 4 hours | 24 hours |
| P4 Low | 8 hours | 72 hours |

These are editable starting values. Each ticket keeps its original deadlines, measured continuously from creation including weekends and holidays. Only a Platform Admin reply or resolution counts as the first response. Resolution must be at least the first response target and at most 30 days. An open ticket escalates when requested or when either target is missed. The queue recalculates on each read and refreshes every 15 seconds while in use. Missed targets remain in all-time totals after resolution. Dates display in the viewer’s local time.

### Customer directory and marketing preferences

With approval, run `sudo bash /opt/cobrowser-managed/manage pilot` on a shared host. This replaces open registration for the whole deployment. Enter one exact, unique lowercase slug and the approved ASCII owner email per workspace. The installer stores a digest of each pair. Protect the configuration and backups as sensitive records. No invitations are sent automatically. Review the approved count and cutoff in Platform Admin → Launch readiness. Expiry closes signup, reissue and new owner verification. Existing users and member invitations continue under normal controls. Use `manage registration` with the full path and answer no to pause registration and remove the roster. Answering yes restores public registration. An upgrade does not start a pilot or authorize paid checkout.

Web signup requires a workspace slug, business email, company name and contact person. Mobile is optional except when requesting promotional calls. Use + and 8–15 digits including the country code. Under **Business and address details**, enter industry, designation, street address, city, state or province, country, postal code, HTTPS website and employee count. The existing signup API also accepts requests without a profile for compatibility. Those registrations receive no marketing opt-ins.

Neither promotional channel is selected by default. Verification activates the submitted preferences. Only the workspace owner can update them in **Organization admin → Company profile**. The owner email is taken from the account. Reconfirm phone preferences after changing the number. Existing workspaces start with their enabled owner email and no marketing permissions. Owners can add their details there. Profile saves record the preference version, time and choices in the audit log. Service emails continue separately.

In **Platform Admin → Customer directory**, search by organization or contact, filter by industry, country and consent channel, then expand an organization to review details. Pending registrations do not expose contact data. **Export customers CSV** refreshes the current choices and exports the filtered organizations. Email and mobile columns are blank for channels without consent. Contact person, designation and street address are omitted when both permissions are off. A channel-specific export omits the other channel. Protect CSV files as personal data and refresh before each campaign. Already downloaded files do not change when permission is withdrawn.

The application does not verify phone ownership or send promotions. Confirm phone ownership and review your privacy notice and campaign permissions before outreach. The signup notice names Ascentic Technologies.

### Weekly on-call shifts and acknowledgements

In **Platform Admin → Support & SLAs**, select an eligible organization. Save its support contact and SLA first. Open **Weekly on-call schedule**, choose **Add shift**, set the start day, UTC times and monitored email, then **Save schedule**. Remove shifts and save to restore fallback coverage. Shifts repeat every week without daylight saving adjustments. Earlier end times cross midnight. Equal times cover 24 hours. Adjacent shifts are allowed, overlapping shifts are rejected. The limit is 100 shifts per organization.

At each on-call delivery attempt, the worker uses the active shift, then the configured on-call address, then Platform Admin. Shift changes do not resend previously delivered alerts. The schedule summary refreshes every 15 seconds. After a conflicting edit, discard your changes and reload before saving again.

Select a ticket to review critical openings, manual escalations and missed deadlines. **Acknowledge escalation** records the signed-in operator and server time for that event. The first acknowledgement wins. Each new escalation is independent. Acknowledging stops future repeats for this alert. It leaves the initial notification, customer response, deadlines and ticket state unchanged. Closed tickets retain their history. Older alerts can lack a recorded delivery address. A mailbox does not grant console access. Only Platform Admin can acknowledge in the console.

### Repeat escalation

In **Platform Admin → Support & SLAs**, select an eligible organization and open **Weekly on-call schedule and repeat escalation**. Save a support contact and SLA first. Repeats start off. Choose **Add escalation level**, enter a delay of 1 to 1,440 minutes and optionally a monitored email address, then **Save schedule**. Leave an address blank for the active shift and normal fallback routing. A fixed address receives that level even when the shift changes. Remove all levels and save to disable repeats.

Each P1 opening, manual escalation and missed deadline has an independent sequence. The first delay starts when the worker first processes the initial on-call alert. Each subsequent delay starts with the preceding level’s first attempt. For example, a 5-minute level followed by a 10-minute level alerts the second recipient about 15 minutes after the initial attempt. The worker queues one level at a time and stops after the final configured level, up to five. Ticket details show the latest repeat attempt and the next scheduled level.

Acknowledgement cancels queued reminders for that event. Resolution cancels all reminders for the ticket. Changing the levels cancels pending repeats across that organization and applies the new sequence to newly processed alerts. Shift-only edits preserve timers. Existing processed alerts are not replayed on upgrade. SMTP retries are separate from escalation timers. An email already being sent can still arrive after cancellation. Only Platform Admin can acknowledge in the application. No SMS or external pager is required.

### Support notifications

Test SMTP in Platform Admin before enabling support. The support contact receives new cases, customer replies, assignments and escalations. Active organization admins who opened a ticket receive confirmation, staff replies, staff escalations and resolution. Messages include priority, event, organization and ticket IDs and a sign-in link. Ticket subjects and messages stay in the application.

P1 openings, explicit escalations and each missed deadline alert the on-call address. Both the desk and on-call inbox receive deadline alerts. A missing route falls back to the registered Platform Admin email. Identical desk and on-call addresses receive one copy. Use the weekly schedule below to route on-call email. External pager integrations, service credits and uptime tracking are outside this release.

The background worker checks PostgreSQL every three seconds. It schedules outstanding targets on open tickets during upgrade. On-time completion suppresses the corresponding alert. Late completion still counts as a breach. Routing uses current settings. SMTP failures retry with increasing delays up to eight attempts. Monitor service logs for “Support email failed”. A crash after SMTP acceptance can result in redelivery. SMTP acceptance does not confirm inbox receipt.

### Dedicated deployments

Use a new server for each organization. The private-cloud profile runs on an existing private VM in your cloud network. The on-premises profile runs on your own server and uses offline release files for subsequent upgrades, repairs and resumes. Both use the same single-host service, local PostgreSQL and Redis, and direct TLS or an existing NGINX virtual host. They require no Docker, cloud account credentials or cloud provisioning. An ordinary **update** retains the current deployment type. A shared server cannot be converted into a dedicated installation in place.

**Prepare the network**

1. Assign a stable private IPv4 address, an internal DNS name and a matching trusted certificate and key. Resolve the name to this server from all clients. Allow inbound HTTPS from the VPN or LAN in the VM security group or host firewall. Keep database, cache and backend ports private. Use an internal SMTP relay with trusted TLS for verification and invitations.
2. List allowed client networks as comma-separated IPv4 CIDRs within 10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16. For example, use `10.40.2.0/24,192.168.50.8/32`. The server address and 127.0.0.1 are also allowed for local probes. The policy covers console, SDK, API and WebSocket upgrades. A proxy or NAT in front of the host changes the visible client IP. Restrict access upstream as well. The installer does not change firewall rules.
3. Use a dedicated host with systemd on Linux. Reserve the internal ports described above. Supply the initial organization owner email separately from the Platform Admin credentials. Treat the installation state and backups as secrets.

**Private cloud**

Download [install.sh](https://github.com/ascentictechnologies-pvt/Co_Browser/releases/download/v1.43.0/install.sh), verify its checksum and run this on the provisioned VM.

```bash
sudo bash install.sh private-cloud
```

**On-premises**

Transfer the offline installer and checksums to the server after installing prerequisites. Use the same file with `private-cloud` for a disconnected VM.

```bash
bash cobrowser-offline-v1.43.0.sh verify
sudo bash cobrowser-offline-v1.43.0.sh on-premises
```

**Activate and verify**

- Run `sudo bash /opt/cobrowser-managed/manage status`. In Platform Admin, review Launch readiness and verify SMTP delivery. Use `manage registration` with the same full path to open enrollment, then create the workspace with the reserved owner email and verify it through email. Close enrollment afterwards. Only the original organization can register.
- In Platform Admin assign an active Enterprise subscription with an appropriate expiry. Enterprise includes both dedicated deployment features by default. The corresponding feature must be enabled for customer sessions. Registration alone does not grant Enterprise access.
- Generate a web snippet from Sites & masking. It uses the dedicated HTTPS origin and /sdk/v1/session.js. For native apps use the exact code from Mobile SDKs, including the fixed HTTPS origin argument. Use trusted internal certificates on every client. A customer outside the allowed networks will not reach the SDK.
- Confirm an allowed client can open the console and a disallowed client cannot. Use `sudo bash /opt/cobrowser-managed/manage networks` to replace the list and restart. Schedule a maintenance window for any restart. Back up before upgrades, store an encrypted copy off-host and periodically rehearse restoration.
- Keep the matching offline file for repair or resume. Verify each new release and use its offline installer with `update`. On-premises maintenance does not query GitHub for updates. Offline installation covers the application archive. SMTP, identity providers, external integrations and calls still require reachable services when used. Configure egress controls separately.

These profiles provide single-server deployments. They do not provision infrastructure, migrate existing organizations, provide automatic failover or include an external license authority.

### SAML single sign-on

Business and Enterprise include SSO by default. Platform Admin can change this feature in Plans. SSO is inactive until the organization owner registers an identity provider. It applies to team access only.

1. Sign in as the organization owner and open **Organization admin → Single sign-on**. Copy the metadata URL (also the entity ID) and assertion consumer service (ACS) URL from this screen. Each organization has its own URLs.
2. In your identity provider, register a SAML 2.0 service provider using this metadata or enter the entity ID and ACS URL exactly. Accept unsigned HTTP-Redirect authentication requests. Return HTTP-POST responses with the request ID, exact destination, issuer and RelayState. Use an unencrypted, individually signed RSA-SHA256 assertion with SHA-256 digest, bearer subject confirmation, matching recipient and InResponseTo, audience, expiry, AuthnStatement and emailAddress NameID. Signing the response alone is insufficient.
3. In CoBrowser enter the exact identity provider entity ID, HTTPS redirect URL without query or fragment, and current PEM public X.509 signing certificate with an RSA key of at least 2048 bits. Keep your private key with your identity provider. The configured provider can authenticate any existing member of the organization, including owners.
4. Save with **Require SSO** unchecked. In a private window enter your tenant ID, select **Sign in with SSO** and complete authentication in the same browser within five minutes. Branded sign-in links already contain the tenant ID. Users must have accepted their invitation and have an enabled account with the same verified email address. Roles come from CoBrowser membership.
5. After testing, optionally require SSO for non-owner members. Owners keep password access for recovery. If the subscription loses SSO while enforcement is selected, the owner can disable SSO to restore password access. Editing or disabling the provider revokes non-owner refresh tokens. Existing access tokens expire within five minutes.

One provider and one certificate are supported per organization. Replace the certificate before expiry and retest. SSO sessions last up to eight hours. Sign-out ends the CoBrowser session locally. Provider-initiated login, single logout, encrypted assertions, automatic provisioning and OpenID Connect are outside this release. No external provider credentials ship with the installer.

### Multiple participants

Business and Enterprise include multiple participants by default. Platform Admin can change the feature in Plans. The organization needs an enabled member account and seat for every teammate. The group shares one customer session and one concurrent session slot.

1. Start a web session and get customer consent. In the live workspace choose **Invite teammate**. Share the code privately with one colleague in your organization. It expires after two minutes. Generating another code invalidates the previous unused code.
2. The colleague signs in with their own account, opens **Sessions → Join a teammate**, pastes the code and chooses **Request access**.
3. The customer checks the displayed email before choosing **Allow teammate** or **Decline**. Finish any control, recording or call first. Repeat for up to three teammates.
4. Teammates see the masked web page. **Send to group** sends messages to the customer, primary agent and approved teammates when chat is enabled. The existing direct chat, calls, recording, annotations and control remain between the original pair. Adding a teammate refreshes the shared view and clears transient chat history.
5. The customer or primary agent can choose **Remove teammate**. A teammate can choose **Leave session**. Reconnecting requires a fresh invitation and customer consent. Ending the session disconnects all viewers.

Use the latest web SDK on customer sites. Reload already open pages after deployment. The native SDKs remain one-to-one.

### Native mobile apps

In Organization Admin open **Mobile SDKs** and choose **Enable mobile**. Business and Enterprise include this feature by default. Copy the public app key and download the SDK from the [v1.43.0 release](https://github.com/ascentictechnologies-pvt/Co_Browser/releases/tag/v1.43.0). Verify each file against SHA256SUMS. Both SDKs default to https://cobrowser.ascentictechnologies.com. For dedicated hosts use the generated code with the private origin from Mobile SDKs. They are distributed separately from the offline server installer.

**Android Views** requires API 26 or later. Place the AAR in app/libs and add `implementation(files("libs/cobrowser-android-v1.43.0.aar"))` to the app dependencies. Import `com.ascentic.cobrowser.CoBrowser`. In the foreground activity’s support button handler use Kotlin like this.

```kotlin
val session = CoBrowser.start(this, rootView, "YOUR_APP_KEY")
session.mask(paymentPanel)
session.label(helpButton, "Help")
```

**iOS UIKit** requires iOS 15 or later and Swift 5.9 or newer. Extract the ZIP, add the directory containing Package.swift as a local package in Xcode and link CoBrowser to your app target. Import `CoBrowser`. In your visible view controller’s support action use Swift like this.

```swift
let session = CoBrowser.start(in: self, root: view, appKey: "YOUR_APP_KEY")
session?.mask(paymentPanel)
session?.label(helpButton, "Help")
```

Use the main thread and start once per screen. Supply your own view references. Keep the handle to call `stop()` when leaving the screen. Customers give the PIN to an agent, review the agent email and choose Allow viewing. End sharing stops updates. Pausing the activity or deactivating the scene also stops sharing. After a connection loss start a new session. Disable mobile revokes the organization key and ends mobile sessions. Re-enable and ship the replacement key to restore access.

The agent sees a simplified layout of up to 120 visible elements, refreshed about once a second. SDKs send geometry, element categories and explicitly supplied labels. Use static public labels only. Never pass live values, names or secrets. Mask sensitive containers including their geometry-dependent content. The outer masked rectangle remains visible. Test your screens before rollout. No screenshot, native text extraction, remote input, audio, video, chat, recording or automatic Compose or SwiftUI semantics are included. App keys identify an organization and can be extracted from installed apps. They do not attest device identity or grant agent access.

### Invoice reconciliation

Use Platform Admin → Revenue. Enter a paid Stripe invoice ID (in_…) to check the account, tenant, customer, currency, amount, payment date and payment record against Stripe. A missing paid invoice can be imported for the current subscription. Resolve mismatches in Stripe before retrying. Reconciliation does not grant access, issue refunds or move money. Owners can view their latest 100 recorded invoices in Billing and open Stripe for invoice documents.

Enable refund.created, refund.updated and refund.failed on the existing signed endpoint. CoBrowser fetches the latest refund list for a paid invoice on each supported notification. Replay missed events or reconcile by invoice ID. Review older invoices manually. A missing check time means refund status has not yet been verified. Unlinked or split payments, multiple invoices per PaymentIntent, non-PaymentIntent payments and results requiring pagination need manual review. Up to 100 refund objects are supported per invoice.

The revenue CSV groups refunds by original payment date within the report window. Only succeeded refunds reduce gross receipts. Pending and failed amounts remain visible. These figures do not establish bank settlement. Compare fees, taxes, disputes, credits and payouts in Stripe separately. Reconciliation is per invoice with no scheduled full account sweep.

### Stripe settings

Open **Platform Admin → Stripe settings**. The active environment and account are shown above the saved profiles. Only Platform Admin can read or change these settings. The first saved change takes precedence over installer settings, including after restart. Protect the database and back up the original CB_MAIL_KEY securely and separately. Restoring one without the other can prevent access to encrypted profiles.

1. Copy the webhook endpoint into the matching Stripe environment. Configure the events below. Use different signing secrets and API keys for test and live.
2. Select **Test settings** for a test installation. Supply a test secret key, signing secret and two distinct recurring Starter and Team fallback price IDs. Explicit plan links in Plans & pricing take precedence. Keep catalog prices within the same Stripe environment.
3. Select **Live settings** on the production installation. Enter the live secret key, signing secret, account ID, portal configuration ID and approved tax treatment. Leave secret fields blank only to reuse saved values for that profile.
4. **Verify and save profile** stores a draft. Enable test checkout only in a separate installation. For live mode run **Check saved live configuration**. This reads account, portal, webhook endpoints (first 100) and recurring prices without creating charges. Use the explicit Basil API version and events below.
5. New live checkout starts paused on installation and upgrade until approved. Verify signed event delivery on a paused live installation and retain independently authorized lifecycle and financial evidence in your review system. The application records an operator attestation and ticket ID. It cannot prove settlement. Never enter keys or customer data in the ticket field.
6. Review every eligible plan and tax configuration, confirm the checklist, enter the approval ticket (for example FIN-123), type ENABLE and choose **Enable live payments**. Activation repeats the checks. Any edited plan needs fresh approval for new checkout. Pause checkout and disable price switching in Stripe before changes. Existing subscriptions and previously issued Stripe links can remain active.
5. **Pause checkout** blocks new sessions. **Disable processing** requires DISABLE and stops incoming payment processing. These actions do not cancel existing subscriptions. To resume, activate the appropriate profile. Review Operator activity and replay missed events. Settings apply to new requests without a server restart.

### Production billing

Upgrades leave online payments disabled unless configured. Keep trial and production databases separate. The first successful checkout session binds the database to test or to one live Stripe account. Legacy Stripe customer links bind to test during migration. Stop if the wrong account or environment is bound. Reconcile existing customer records before any data migration.

1. Validate prices, currencies, tax treatment, cancellation terms, refunds and customer notices with your finance owner. Test Checkout and the portal with Stripe test credentials on a separate installation. Use the billing action in test mode and supply two distinct Starter and Team test prices. Leave the production server disabled until approved.
2. Set up a dedicated Stripe account with charges enabled. Configure the [customer portal](https://docs.stripe.com/customer-management/configure-portal) with invoice history, payment method updates and cancellations. Choose cancellation timing. For optional plan changes, allow only price changes with immediate invoicing (always_invoice) and list only enabled catalog prices. Remove retired prices from the portal before archiving plans.
3. Create an HTTPS webhook at `https://cobrowser.ascentictechnologies.com/v1/webhooks/stripe` (substitute your host) using API version 2025-04-30.basil. Subscribe to customer.subscription.created, customer.subscription.updated, customer.subscription.deleted, invoice.paid, invoice.payment_failed and invoice.payment_action_required, refund.created, refund.updated and refund.failed. Configure [Stripe retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries), failed-payment emails and receipts in Stripe. Monitor delivery errors and replay missed events.
4. Use Stripe settings above to save the live profile. Automatic tax requires Stripe Tax setup. Manual adds no tax rates. Verify invoice totals before launch. The installer billing command remains available for initial configuration before settings are saved in Platform Admin.
5. In Plans & pricing set each approved price, currency, period and Stripe recurring price ID. Use a single licensed flat price per subscription. Create a new plan for different linked pricing. Activate only after financial review. Existing checkout links, portal changes and renewals continue while checkout is paused.
6. Confirm a separately authorized payment, renewal, failure, recovery, prorated change, invoice download and cancellation before broad rollout. Owners use Billing to refresh or open Stripe. Live access requires an active subscription, matching customer, plan and quantity, a paid latest invoice and a future period end. Refunds and disputes require staff review in the [Stripe Dashboard](https://docs.stripe.com/refunds). Decide separately whether to cancel the subscription. Reconcile gross invoice exports by ID and currency against Stripe payments, taxes, credits, refunds, disputes, fees and payouts. CoBrowser does not automate net settlement or refund accounting.

### Workspace onboarding

Configure SMTP in Platform Admin → Email settings. Submit a test and confirm inbox receipt before opening registration. Refresh delivery history to inspect the most recent 100 submissions within seven days. Redis history is temporary. SMTP acceptance does not verify inbox receipt. Review provider logs for bounces.

On the sign-in screen open Forgot password or tenant ID. Enter your registered address for tenant IDs (up to 25 enabled memberships) or a single-use 20-minute reset link. Resetting the shared password invalidates previous membership credentials across workspaces. Organization SSO requirements still apply. For pending signup, enter the original slug and address to replace the 24-hour verification link while registration is open. Requests give a neutral response and are limited per IP and address. The in-memory queue can lose unsent requests during restart. Retry after two minutes.

Owners can open Getting started to check website verification, invite teammates, cancel or replace invitations, and check for a consented site session. Test the installed snippet and masking on each real site before onboarding customers.

### Backup and recovery

Use the installed manager as root on Linux. On macOS use bash ~/.cobrowser/manage as the installing user. Allow space for the dump, private temporary files, encrypted archives, the restored cluster and the old cluster. Protect the server volume with disk encryption. Only restore archives you trust.

1. Run `sudo bash /opt/cobrowser-managed/manage backup`. Save **recovery.key** separately in a protected, offline secret store before relying on the backup. Never paste the key into chat, logs or tickets. Loss of this key makes recovery impossible. A local archive and key on the same disk cannot recover from loss of the host.
2. Run `sudo bash /opt/cobrowser-managed/manage schedule`. Defaults are 02:15 server time and 14 daily copies. Linux uses a persistent systemd timer. macOS uses a login LaunchAgent. Choose local storage or the absolute mount point of a dedicated private volume. External copies have independent retention. A disconnected mount fails the copy. Use `daily` to run immediately and `unschedule` to disable. Local pruning applies to daily archives only and runs after a successful copy. Manual and safety copies require operator cleanup.
3. Run `sudo bash /opt/cobrowser-managed/manage backups` to list archive names and byte counts. In Platform Admin → System health, refresh to see the last successful backup and rehearsal, configured schedule and failed or overdue runs. Check `journalctl -u cobrowser-managed-backup.service` on Linux. Scheduling conflicts with maintenance can skip a run. Check free space and alert on missed backups externally.
4. Run `sudo bash /opt/cobrowser-managed/manage rehearse ARCHIVE.cbr` with a listed filename. The manager authenticates the archive, restores to a temporary socket-only PostgreSQL cluster, checks the scope secret, unscoped tenant access, reporting and schema, then removes the test cluster. Repeat after deployment and at least monthly. Record duration and independently verify representative customer data. A daily schedule can lose a day of changes or more if a run fails.
5. For server loss, prepare a working installation with the same CoBrowser version, host, profile and PostgreSQL major version. Dedicated installations require the original tenant ID. Use rehearse-file with the original key and an external archive as described below. Preserve the replacement host’s own recovery key separately. Recreate external Nginx, certificates, DNS, service settings and mounted storage. Run a rehearsal first.
6. For a planned recovery, block customer traffic and outbound notifications, stop new writes and review the recovery point. The managed server must be running for a safety backup. Run `sudo bash /opt/cobrowser-managed/manage restore ARCHIVE.cbr`. After validation type RESTORE followed by a space and the exact filename. This restores PostgreSQL, tenant scope and mail encryption keys. It keeps current host configuration, rotates signing keys and ends sessions. It does not replace host files from archive contents. Database-backed settings and queued jobs revert to the snapshot. Review pending messages, Stripe state, webhooks, customer deletions and operator access before reopening.
7. If activation fails the manager attempts to put the previous cluster and settings back. Keep the safety archive and before-restore directory until sign-in, tenant isolation, SDK, email and health checks pass. A power loss during cutover requires manual intervention. Preserve both clusters and restore matching state before restarting. Redis, external logs and shared Nginx files are outside the archive. Older pre-upgrade dumps under backups are unencrypted and require separate protection and the matching older recovery procedure.

### Off-server recovery

Use a private remote volume with restricted access, encryption in transit and independent retention. The source host can write to this volume, so maintain immutable snapshots or separate versioning at the destination. Never store recovery.key alongside the archives. Copy the existing key privately to a separate offline secret store and test that copy. A disk or mount on the production machine alone cannot protect against loss of that machine.

1. Run `sudo bash /opt/cobrowser-managed/manage schedule` and enter the remote mount point when prompted. Verify the mount source before enabling it. Use `local` to disable transfers. Local daily retention does not delete remote files.
2. Run `sudo bash /opt/cobrowser-managed/manage drill-on` then `sudo bash /opt/cobrowser-managed/manage daily`. This creates a real daily backup and counts toward local retention. The manager flushes and reads the temporary encrypted copy, compares SHA-256, and publishes it by rename. With a mirror configured, the weekly test reads the remote copy. Otherwise it tests local storage. Use `drill-off` to stop weekly tests.
3. A copy failure leaves the local backup intact. The host monitor retries the latest failed transfer after 15 minutes while the mirror remains configured. Use `mirror-retry` for immediate retry. New backups supersede older pending transfers. Review Platform Admin → System health and the managed incident log. A missed rehearsal retries on the next scheduled daily backup. Keep the mount responsive because a stalled network filesystem can delay the host monitor.
4. On an isolated replacement installation of the same release, profile, host name and PostgreSQL major version, run `sudo bash /opt/cobrowser-managed/manage rehearse-file`. Supply the absolute archive path and a separate 32-byte recovery key file owned by the installing account with mode 0600. Files are read in place. The managed recovery.key on the replacement host remains unchanged.
5. Follow the recovery precautions above before running `restore-file`. The manager authenticates and validates the archive, asks for explicit confirmation, and takes a local safety backup before switching clusters. Retain both recovery keys separately if they differ. Verify login, customer consent, SDK, existing sites, billing and scheduled backups before resuming traffic. No automatic production cutover occurs.

### Session capacity

On Linux with shared Nginx and cgroup v2, the managed service (API, supervisor, PostgreSQL and Redis) gets half of host logical CPU capacity, CPU and I/O weights of 50, a soft memory pressure threshold at 40% of host RAM and a 1024 task ceiling. Scheduled Linux backups use nice 10 and weights of 20. Shared Nginx and other sites remain outside this group. I/O weights depend on kernel and device support. MemoryHigh permits bursts and does not guarantee a memory reservation. Use systemctl edit cobrowser-managed for persistent overrides and review systemctl show cobrowser-managed after restart. Check Platform Admin session capacity and infrastructure alerts for missing limits, memory pressure and task usage at 90%.

Run `CB_ROUNDS=20 CB_FRAME_BYTES=4096 bash infra/capacity.sh 50 100 250 500` on an isolated test host. Keep report.json with the matching logs. Each tier must deliver every payload, stay below 300 ms p95 and return both readiness probes every round under 2500 ms. Process samples cover the API replicas and Redis. To certify a deployment, repeat on matching hardware with the same resource controls and representative tenant, recording, network and backup activity. Review throttling and competing workloads before setting a limit. A local relay pass alone cannot establish production capacity.

Open Platform Admin → Operations → System health and press Refresh. A limit of 0 observes usage without adding a global restriction. The maximum applies to all organizations sharing the database. Set the warning percentage for a dashboard warning, then save. Changes are audited. If another admin saved first, refresh and review their changes before retrying.

A slot is reserved from pairing through consent, active sharing and reconnection. Ended and expired sessions free the slot. At the limit, a new claim receives HTTP 409 with code `platform_capacity`. Retry the same PIN before it expires. Reducing the cap preserves ongoing sessions. Each organization's existing subscription checks still apply. Waiting PINs, viewer count, recording size and audio or video traffic are separate from this limit.

The platform samples reserved slots each minute, retaining seven days of anonymous counts. Inspect sample freshness, peak and P95 alongside local CPU, memory, disk, database and network telemetry. Minute samples can miss spikes. Recording storage is the allocated database size including indexes. Request latency covers the most recent 4,096 completed /v1 requests within a minute on the responding instance. Frame counters and outgoing payload bytes reset at process restart and exclude protocol overhead. These figures are available to Platform Admin through GET /v1/platform/capacity.

Before imposing a limit, measure representative busy periods and test a comparable isolated deployment with the expected recording, participant and network mix. Leave headroom below the first sustained bottleneck. Roll back a restrictive setting by saving 0. Avoid running benchmarks against a customer installation.

From a source checkout with local test prerequisites, run `bash infra/capacity.sh` for 100, 500 and 1,000 rooms or `CB_ROUNDS=10 CB_FRAME_BYTES=4096 bash infra/capacity.sh 100 250` for a custom profile. See .local/capacity.*/summary.txt. Each room uses two SignalR connections and sends a snapshot followed by deltas. The test checks complete delivery and P95 below 300 ms. Synthetic rooms use a seeded tenant, two loopback replicas and 32 parallel publishers. Results exclude real browser rendering, signup, media and recording workloads.

### Infrastructure monitoring

On Linux run `sudo bash /opt/cobrowser-managed/manage monitor-on` to install the one-minute systemd timer. On macOS use `bash ~/.cobrowser/manage monitor-on` in the installing login session. Run `monitor` for an immediate check, `incidents` for current JSON, or `monitor-off` to disable. Inspect Linux logs with `journalctl -u cobrowser-managed-monitor.service`. The monitor shares the installation lock and may skip a sample during maintenance.

The monitor checks the supervisor, PostgreSQL, Redis, local HTTPS with the configured hostname, health, readiness, console, customer demo, SDK content, storage and five-minute load per core. It checks available memory on Linux and backup freshness when scheduled. Investigate readiness taking 2.5 seconds, a certificate with fewer than 14 days left, less than 10% disk space or 5% available memory, load above twice the core count, and missing, failed or older than 26-hour backups.

Two consecutive failing samples open an incident. The next successful sample resolves it. Events are logged locally and batched for the current Platform Admin through saved SMTP settings. Open incidents repeat hourly. Failed mail attempts retry after five minutes. Event history and the pending queue are each limited to 100 transitions. If PostgreSQL is unavailable, messages wait for access to the administrator and mail settings. SMTP acceptance does not confirm inbox receipt.

Platform Admin clients can request `GET /v1/platform/infrastructure` or read `launch.infrastructure` in reports. The response has available and stale flags plus status when available. Status includes at, checks, metrics, failures, active, events, pending and delivery timestamps. Timestamps are Unix seconds. Samples older than four minutes are stale. No new console screens are required for the CLI or API. The watcher runs outside the API but on the same machine. Arrange an independent external uptime check for host, public DNS and network outages.

### External monitoring

Run the probe on a separate network with Python 3.9+ and curl. Copy `external_monitor.py` from the verified application archive to the monitoring host. For example, run `python3 -I external_monitor.py cobrowser.ascentictechnologies.com`. It needs no application credentials and makes only unauthenticated HTTPS GET requests.

### Private SMTP monitoring

The hosted GitHub probe is disabled. Run the companion on a separate Linux systemd host with Python 3.9+, curl, CA certificates, a public DNS resolver and access to an independent SMTP service. Choose a host outside the application network and power supply. The monitor needs no access to the application database.

Download cobrowser-private-monitor-v1.24.0.tar.gz and its .sha256 file from the v1.24.0 release. In a new directory run these commands.

```sh
sha256sum -c cobrowser-private-monitor-v1.24.0.tar.gz.sha256
tar xzf cobrowser-private-monitor-v1.24.0.tar.gz
sudo bash install.sh
```

Enter the public DNS name, SMTP host, port (465 for implicit TLS or 587 for STARTTLS), username, password, sender and recipient. Credentials are stored locally in a root-only file under /var/lib/cobrowser-external. Confirm the test email arrived before enabling the timer.

The timer checks every five minutes. Three failed samples 15 seconds apart trigger an outage email. While down, hourly reminders follow. Recovery sends a separate message. Pending messages retry on the next tick, retaining the latest 20 events. Inspect failures with `sudo journalctl -u cobrowser-external.service`. Stop the timer with `sudo systemctl disable --now cobrowser-external.timer`. A failed monitor host or unavailable SMTP provider can delay alerts.

During an incident, check the domain from another network. If reachable, inspect the managed service, Nginx, PostgreSQL and Redis with the local monitoring commands above. Check the runner log for a checkout or probe error before treating a failed workflow as a server outage. No probe restarts services.

### Privacy and data governance

**Workspace owner → Company profile** provides correction, a JSON copy of the verified company profile, request and consent history, withdrawal of both offer channels and confirmed clearing of company and contact details. Type ERASE only when ready. This operation leaves the owner login email and workspace intact. Refresh before acting on a revision conflict. Treat downloaded files as sensitive.

**Platform Admin → Customer directory → Privacy requests** lists tenant IDs, request references, categories and timestamps. Owners can file access, correction, erasure, restriction, portability or objection requests. One open request per category is allowed per workspace. The database records each transition in tenant audit history. No free-form identity documents are stored in cases.

1. Assign an operator to check the queue daily. Start review, verify identity and determine the scope through an approved private channel. Track applicable deadlines in your operations system. Provide an alternate contact for locked accounts and visitors through the customer's privacy notice.
2. Inventory affected systems including user accounts, recordings, support, integration destinations, sales exports and backups. Stop affected downstream use where required. Check current marketing preferences before each campaign. Purge obsolete copies. Service mail is separate.
3. Complete or decline the request after evaluating applicable retention obligations and holds. Deliver the result and any explanation privately. Only then mark the case fulfilled or declined. Neither status initiates deletion, restricts processing or sends a notification.
4. Record a retention owner and disposal schedule for each store. Review plan recording expiry and backup rotation. Profile clearing does not remove authentication, billing, support, audit, case records or prior backups. Before reopening after recovery, reapply withdrawals and erasures made since the recovery point and reconcile request status against independent records.

Publish an approved notice and contact channel for each deployment. This release provides operational tools. Compliance decisions, retention periods and independent review remain with the operator.

### Universal SDK compatibility

Keep the one generated script in a persistent top-level layout, outside the framework's replaceable application root. The stable /sdk/v1/session.js path updates on managed upgrades. Pinned installations need the new build on both sides for horizontal remote scrolling. Test on a verified staging domain with synthetic data first.

The viewer mirrors supported horizontal and vertical overflow panels. Under a separate control grant, wheel events scroll the nearest eligible panel or its parent at a boundary. Shift-wheel selects horizontal movement. Ctrl-wheel remains with the browser. Private fields and forms remain excluded from remote control.

Replacing the document body ends active sharing and restores an idle widget. Removing the widget directly ends sharing and respects removal. Navigation with a normal browser reload still uses the existing session restoration flow. Test CSS visibility, restrictive content policies and custom routers on the target site. Closed component trees, third-party frames, media and canvas content remain outside DOM replay.

### Hosted page security

Managed HTTPS sends a one-year HSTS policy for the CoBrowser hostname only. Keep TLS available through rollback. Hosted console and customer pages reject framing. Embed the JavaScript SDK on customer sites. It keeps its own cross-origin delivery headers and runs under the customer site's policy. Browser audio and video still require user permission. Reverse proxies must preserve response headers and avoid caching HTML, API or authentication responses. Check that any extra proxy policies are compatible.

