---
title: "Tools & Providers"
description: "Index of digital privacy tools and providers evaluated against our 4-tier privacy and security matrix, including verified incident history."
---

An index of digital privacy and security tools evaluated against our 4-tier framework. We provide transparent facts, verified incident history, and our personal opinions—you make the final choice.

<div id="referral-disclosure" class="disclosure-box">
  <strong>Transparency &amp; Referral Disclosure:</strong> Stop Snooping is ad-free and tracker-free. Where a listed provider offers an official referral program, we may include a clearly labeled <code>ref</code> link (with <code>rel="sponsored"</code>) so readers can support the site at no extra cost. Referral links are offered neutrally across providers wherever available and <strong>never</strong> influence a provider's tier, breach disclosure, sort order, or recommendation. Hover over any <strong>Previous Breach</strong> badge for incident details and remediation context.
</div>

<nav class="tools-toc" aria-label="Tool categories">
  <a href="#domain-registrars">Domain Registrars (9)</a>
  <a href="#email-routing">Email Aliasing &amp; Catch-All Routing (8)</a>
  <a href="#encrypted-email">Encrypted Mailboxes (10)</a>
  <a href="#secure-email-clients">Secure Email Clients (4)</a>
  <a href="#password-managers">Passwords &amp; Authentication (17)</a>
  <a href="#authenticator-2fa">Authenticator &amp; 2FA Apps (9)</a>
  <a href="#hardware-authentication">Hardware-based Authentication (9)</a>
</nav>

### <span id="domain-registrars">Domain Registrars</span>

<div class="tools-table-wrap">

| Provider | Tier | Anonymous | Open source | Deployment | Platform | Recommended | Previous Breach | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| <a href="https://porkbun.com/" rel="noopener noreferrer"><strong>Porkbun</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Free WHOIS privacy, at-cost renewals |
| <a href="https://www.cloudflare.com/products/registrar/" rel="noopener noreferrer"><strong>Cloudflare</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | <span class="badge badge-breach" title="Aug–Sep 2025: Third-party Salesloft/Drift supply-chain attack accessed Cloudflare&#x27;s Salesforce support instance (support tickets &amp; 104 API tokens). Core DNS, edge network, and registrar remained unaffected. (2023 internal Atlassian server incident also contained with no customer impact.)">2025 ⓘ</span> | Zero markup wholesale domain pricing |
| <a href="https://njal.la/" rel="noopener noreferrer"><strong>Njalla</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | — | Cloud | Web | — | — | Anonymous privacy-shield proxy |
| <a href="https://1984.hosting/" rel="noopener noreferrer"><strong>1984 Hosting</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | — | Cloud | Web | — | — | Icelandic privacy-first registrar accepting crypto |
| <a href="https://www.namecheap.com/" rel="noopener noreferrer"><strong>Namecheap</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web | — | <span class="badge badge-breach" title="Feb 2023: Compromised third-party email delivery channel (SendGrid) used to send phishing emails (DHL/MetaMask) to customers. Core registrar database and accounts were not breached.">2023 ⓘ</span> | Established registrar with free privacy |
| <a href="https://www.infomaniak.com/" rel="noopener noreferrer"><strong>Infomaniak</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web | — | <span class="badge badge-breach" title="Dec 2026: Targeted incident exposed encrypted web-hosting database backups on a single backup server (&lt;0.2% of customers). Core logins, standalone email, and cloud storage were unaffected.">2026 ⓘ</span> | Swiss jurisdiction & EU privacy |
| <a href="https://www.ovhcloud.com/" rel="noopener noreferrer"><strong>OVHcloud</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web | — | — | Major EU registrar under GDPR jurisdiction |
| <a href="https://www.hover.com/" rel="noopener noreferrer"><strong>Hover</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web | — | — | Clean registrar with free WHOIS privacy and no upsells |
| <a href="https://www.spaceship.com/" rel="noopener noreferrer"><strong>Spaceship</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web | — | — | Low-cost modern registrar with free WHOIS privacy (Namecheap group) |

</div>

---

### <span id="email-routing">Email Aliasing & Catch-All Routing</span>

<div class="tools-table-wrap">

| Provider | Tier | Anonymous | Open source | Deployment | Platform | Recommended | Previous Breach | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| <a href="https://simplelogin.io/" rel="noopener noreferrer"><strong>SimpleLogin</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Hybrid | Web, iOS, Android, extensions | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Open-source, send & receive aliases, PGP |
| <a href="https://www.cloudflare.com/products/email-routing/" rel="noopener noreferrer"><strong>Cloudflare</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | <span class="badge badge-breach" title="Aug–Sep 2025: Third-party Salesloft/Drift supply-chain attack accessed Cloudflare&#x27;s Salesforce support instance (support tickets &amp; 104 API tokens). Core DNS, edge network, and registrar remained unaffected. (2023 internal Atlassian server incident also contained with no customer impact.)">2025 ⓘ</span> | Free custom domain catch-all forwarding |
| <a href="https://forwardemail.net/" rel="noopener noreferrer"><strong>ForwardEmail</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Hybrid | Web | — | — | Open-source custom-domain forwarding & encrypted IMAP |
| <a href="https://addy.io/" rel="noopener noreferrer"><strong>Addy.io</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Hybrid | Web, extensions | — | — | Open-source forwarding with GPG support |
| <a href="https://relay.firefox.com" rel="noopener noreferrer"><strong>Firefox Relay</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | Yes | Cloud | Web, Firefox extension | — | — | Email masks; phone masking in select countries |
| <a href="https://duckduckgo.com/email" rel="noopener noreferrer"><strong>DuckDuckGo Email Protection</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web, app, extension | — | — | @duck.com aliases strip trackers |
| <a href="https://ironvest.com" rel="noopener noreferrer"><strong>IronVest</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web, iOS, Android, extensions | — | — | Masked emails, cards and biometrics |
| <a href="https://support.apple.com/en-us/105078" rel="noopener noreferrer"><strong>Apple Hide My Email</strong></a> | <span class="tier-pill tier-T2">T2</span> | — | — | Cloud | iOS, macOS | — | — | Built into iOS/macOS, vendor-locked |

</div>

---

### <span id="encrypted-email">Encrypted Mailboxes</span>

<div class="tools-table-wrap">

| Provider | Tier | Anonymous | Open source | Deployment | Platform | Recommended | Previous Breach | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| <a href="https://proton.me/mail" rel="noopener noreferrer"><strong>Proton Mail</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | <span title="Open-source client apps or firmware; backend or hardware elements are closed source">Client</span> | Cloud | Web, iOS, Android, Bridge | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Swiss zero-access PGP storage, custom domains |
| <a href="https://tuta.com/" rel="noopener noreferrer"><strong>Tuta</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | <span title="Open-source client apps or firmware; backend or hardware elements are closed source">Client</span> | Cloud | Web, iOS, Android, Desktop | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | German jurisdiction, post-quantum encryption |
| <a href="https://mailbox.org/" rel="noopener noreferrer"><strong>Mailbox.org</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | — | Cloud | Web, iOS, Android | — | — | Independent German privacy provider |
| <a href="https://posteo.de/" rel="noopener noreferrer"><strong>Posteo</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | — | Cloud | Web | — | — | Green hosting, anonymous payment options |
| <a href="https://www.infomaniak.com/en/ksuite/service-mail" rel="noopener noreferrer"><strong>Infomaniak Mail</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web, iOS, Android | — | <span class="badge badge-breach" title="Dec 2026: Infomaniak web-hosting backup server incident (&lt;0.2% of hosting accounts); standalone email infrastructure was unaffected.">2026 ⓘ</span> | Swiss privacy-respecting mail & custom domains (not zero-access E2EE) |
| <a href="https://soverin.com/" rel="noopener noreferrer"><strong>Soverin</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web, IMAP | — | — | Ad-free Dutch privacy email with custom domain support |
| <a href="https://disroot.org/" rel="noopener noreferrer"><strong>Disroot</strong></a> | <span class="tier-pill tier-T3">T3</span> | Yes | Yes | Cloud | Web, IMAP | — | — | Nonprofit community-run privacy email and tools |
| <a href="https://startmail.com" rel="noopener noreferrer"><strong>StartMail</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web | — | — | Easy PGP; unlimited aliases |
| <a href="https://runbox.com" rel="noopener noreferrer"><strong>Runbox</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web | — | — | Strong privacy laws; renewable-powered |
| <a href="https://fastmail.com" rel="noopener noreferrer"><strong>Fastmail</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | Web, iOS, Android | — | — | Private, ad-free, fast UX & custom domains (not zero-access E2EE) |

</div>

---

### <span id="secure-email-clients">Secure Email Clients</span>

<div class="tools-table-wrap">

| Provider | Tier | Anonymous | Open source | Deployment | Platform | Recommended | Previous Breach | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| <a href="https://thunderbird.net" rel="noopener noreferrer"><strong>Thunderbird</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Offline | Win, macOS, Linux, Android | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Open-source desktop & Android client with built-in OpenPGP |
| <a href="https://email.faircode.eu" rel="noopener noreferrer"><strong>FairEmail</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Offline | Android | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Privacy-first open-source Android client with tracker stripping & PGP |
| <a href="https://mailvelope.com" rel="noopener noreferrer"><strong>Mailvelope</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | Yes | Offline | Browser extension | — | — | PGP inside Gmail and other webmail |
| <a href="https://support.apple.com/mail" rel="noopener noreferrer"><strong>Apple Mail</strong></a> | <span class="tier-pill tier-T2">T2</span> | — | — | Offline | iOS, macOS | — | — | Built-in client; Mail Privacy Protection proxies tracking pixels & hides IP |

</div>

---

### <span id="password-managers">Passwords & Authentication</span>

<div class="tools-table-wrap">

| Provider | Tier | Anonymous | Open source | Deployment | Platform | Recommended | Previous Breach | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| <a href="https://bitwarden.com/" rel="noopener noreferrer"><strong>Bitwarden</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Hybrid | All platforms + Web | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Open-source, audited, zero-knowledge vault |
| <a href="https://github.com/dani-garcia/vaultwarden" rel="noopener noreferrer"><strong>Vaultwarden</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Self Hosted | All Bitwarden clients | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Lightweight self-hosted Bitwarden-compatible server in Rust |
| <a href="https://keepassxc.org/" rel="noopener noreferrer"><strong>KeePassXC</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Offline | Win, macOS, Linux | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | 100% offline local encrypted database with passkey & TOTP support |
| <a href="https://github.com/PhilippC/keepass2android" rel="noopener noreferrer"><strong>KeePass2Android</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Offline | Android | — | — | Mature open-source KeePass client for Android |
| <a href="https://www.passwordstore.org/" rel="noopener noreferrer"><strong>Pass (Unix Password Store)</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Offline | Linux, macOS, Android, iOS | — | — | GPG-encrypted flat-file CLI vault synced via Git |
| <a href="https://proton.me/pass" rel="noopener noreferrer"><strong>Proton Pass</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | <span title="Open-source client apps or firmware; backend or hardware elements are closed source">Client</span> | Cloud | All platforms | — | — | Client-open-source vault with built-in email aliases; Swiss jurisdiction |
| <a href="https://keepassdx.com" rel="noopener noreferrer"><strong>KeePassDX</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Offline | Android | — | — | KeePass-compatible, offline |
| <a href="https://keepassium.com" rel="noopener noreferrer"><strong>KeePassium</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Offline | iOS, macOS | — | — | Open-source offline KeePass client for iOS & macOS |
| <a href="https://1password.com" rel="noopener noreferrer"><strong>1Password</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | All platforms | — | — | Polished UX; family plans, Travel Mode |
| <a href="https://strongboxsafe.com" rel="noopener noreferrer"><strong>Strongbox</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | Yes | Offline | iOS, macOS | — | — | KeePass/PwSafe formats, local-first (acquired by Applause in Mar 2025) |
| <a href="https://nordpass.com" rel="noopener noreferrer"><strong>NordPass</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | All platforms | — | — | From the Nord family; XChaCha20 |
| <a href="https://dashlane.com" rel="noopener noreferrer"><strong>Dashlane</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | All platforms | — | — | Cloud vault with bundled VPN and breach alerts |
| <a href="https://keepersecurity.com" rel="noopener noreferrer"><strong>Keeper</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | All platforms | — | — | Strong enterprise heritage |
| <a href="https://enpass.io" rel="noopener noreferrer"><strong>Enpass</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Offline | All platforms | — | — | Local vault; sync via your own cloud |
| <a href="https://roboform.com" rel="noopener noreferrer"><strong>RoboForm</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Cloud | All platforms | — | — | Veteran form-filler |
| <a href="https://support.apple.com/guide/iphone/use-the-passwords-app-iphf9219d8c9/ios" rel="noopener noreferrer"><strong>Apple Passwords</strong></a> | <span class="tier-pill tier-T2">T2</span> | — | — | Cloud | iOS, macOS, visionOS | — | — | System keychain with passkey support |
| <a href="https://www.lastpass.com/" rel="noopener noreferrer"><strong>LastPass</strong></a> | <span class="tier-pill tier-T1">T1</span> | — | — | Cloud | All platforms | <span class="badge badge-rec-no" title="Not recommended by Stop Snooping">No</span> | <span class="badge badge-breach" title="Aug &amp; Dec 2022: Attackers breached dev systems and cloud backups, stealing encrypted customer vaults along with unencrypted URLs, emails, and billing metadata.">2022 ⓘ</span> | Closed-source cloud vault; severe 2022 encrypted vault & metadata breach |

</div>

---

### <span id="authenticator-2fa">Authenticator & 2FA Apps</span>

<div class="tools-table-wrap">

| Provider | Tier | Anonymous | Open source | Deployment | Platform | Recommended | Previous Breach | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| <a href="https://ente.io" rel="noopener noreferrer"><strong>Ente Auth</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Hybrid | iOS, Android, Desktop | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Encrypted sync and offline export |
| <a href="https://getaegis.app" rel="noopener noreferrer"><strong>Aegis Authenticator</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Offline | Android | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Open-source encrypted local Android vault with easy export |
| <a href="https://2fas.com" rel="noopener noreferrer"><strong>2FAS</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Hybrid | iOS, Android | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Open-source, no account required, optional encrypted cloud backup |
| <a href="https://www.yubico.com/products/yubico-authenticator/" rel="noopener noreferrer"><strong>Yubico Authenticator</strong></a> | <span class="tier-pill tier-T4">T4</span> | Yes | Yes | Offline | Win, macOS, Linux, iOS, Android | — | — | Stores TOTP secrets directly inside a hardware YubiKey |
| <a href="https://bitwarden.com/products/authenticator/" rel="noopener noreferrer"><strong>Bitwarden Authenticator</strong></a> | <span class="tier-pill tier-T3">T3</span> | Yes | Yes | Offline | iOS, Android | — | — | Standalone open-source TOTP app with optional Bitwarden sync |
| <a href="https://proton.me/authenticator" rel="noopener noreferrer"><strong>Proton Authenticator</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | <span title="Open-source client apps or firmware; backend or hardware elements are closed source">Client</span> | Hybrid | iOS, Android, Desktop | — | — | Standalone open-source client; optional E2EE sync via Proton |
| <a href="https://safety.google/authentication/" rel="noopener noreferrer"><strong>Google Authenticator</strong></a> | <span class="tier-pill tier-T2">T2</span> | — | — | Cloud | iOS, Android | — | — | Basic TOTP; optional cloud sync |
| <a href="https://www.microsoft.com/en-us/security/mobile-authenticator-app" rel="noopener noreferrer"><strong>Microsoft Authenticator</strong></a> | <span class="tier-pill tier-T2">T2</span> | — | — | Cloud | iOS, Android | — | — | Push approvals for Microsoft accounts |
| <a href="https://authy.com" rel="noopener noreferrer"><strong>Authy</strong></a> | <span class="tier-pill tier-T1">T1</span> | — | — | Cloud | iOS, Android | <span class="badge badge-rec-no" title="Not recommended by Stop Snooping">No</span> | <span class="badge badge-breach" title="Jul 2024: Unauthenticated API endpoint leaked 33M user phone numbers (TOTP seeds not exposed). Aug 2022: Twilio employee phishing compromised 93 Authy accounts.">2022, 2024 ⓘ</span> | Twilio cloud TOTP; desktop discontinued (2024), phone-number tied, difficult token export |

</div>

---

### <span id="hardware-authentication">Hardware-based Authentication</span>

<div class="tools-table-wrap">

| Provider | Tier | Anonymous | Open source | Deployment | Platform | Recommended | Previous Breach | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| <a href="https://www.yubico.com/" rel="noopener noreferrer"><strong>YubiKey</strong></a> | <span class="tier-pill tier-T4">T4</span> | — | — | Offline | USB-A/C, NFC | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | <span class="badge badge-breach" title="Sep 2024 (EUCLEAK): Side-channel key-cloning flaw in Infineon chips on older firmware; requires hours of physical access and specialized lab equipment (not remotely exploitable).">2024 ⓘ</span> | Industry-standard FIDO2/WebAuthn, PGP & TOTP hardware security keys |
| <a href="https://www.token2.com/" rel="noopener noreferrer"><strong>Token2</strong></a> | <span class="tier-pill tier-T4">T4</span> | — | <span title="Open-source client apps or firmware; backend or hardware elements are closed source">Client</span> | Offline | USB-A/C, NFC | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | Swiss FIDO2-certified keys with open-source PIN+ firmware; budget-friendly |
| <a href="https://nitrokey.com" rel="noopener noreferrer"><strong>Nitrokey 3</strong></a> | <span class="tier-pill tier-T4">T4</span> | — | Yes | Offline | USB-C/A, NFC | <span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span> | — | German open-source hardware and firmware FIDO2/OpenPGP key |
| <a href="https://onlykey.io" rel="noopener noreferrer"><strong>OnlyKey</strong></a> | <span class="tier-pill tier-T4">T4</span> | — | Yes | Offline | USB-A/C | — | — | Onboard PIN pad; plausible deniability |
| <a href="https://solokeys.com" rel="noopener noreferrer"><strong>SoloKeys 2</strong></a> | <span class="tier-pill tier-T4">T4</span> | — | Yes | Offline | USB-A/C, NFC | — | — | Fully open-source FIDO2 key |
| <a href="https://thetis.io/" rel="noopener noreferrer"><strong>Thetis FIDO2 Keys</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Offline | USB-A/C, NFC | — | — | Affordable FIDO2/U2F security keys |
| <a href="https://www.yubico.com/products/security-key/" rel="noopener noreferrer"><strong>Yubico Security Key</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Offline | USB-A/C, NFC | — | — | Budget FIDO2-only option |
| <a href="https://store.google.com" rel="noopener noreferrer"><strong>Google Titan Security Key</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Offline | USB-C, NFC | — | — | FIDO2 passkey security key from Google |
| <a href="https://ft-safe.com" rel="noopener noreferrer"><strong>Feitian ePass Keys</strong></a> | <span class="tier-pill tier-T3">T3</span> | — | — | Offline | USB-A/C, NFC | — | — | Budget FIDO2 keys |

</div>

---

### Legend & Criteria

- **Tier**: Level of privacy and security the tool or service provides:
  - **Exposed (`T1`)**: Default or high-risk privacy practices — avoid.
  - **Basic (`T2`)**: Better than default, with significant trade-offs or vendor lock-in.
  - **Advanced (`T3`)**: Strong privacy and security balanced with everyday usability.
  - **Secure (`T4`)**: Maximum privacy/security (zero-access encryption, open source, minimal metadata, or offline/self-hosted control).
- **Anonymous**:
  - **Yes** if signup and payment (or offline/account-free use) can be completed without personal identity/KYC (no phone/ID verification; accepts cash, Monero, or requires no account).
- **Open source**:
  - **Yes**: Full stack (client applications and server/backend, or complete local software/firmware) is open source.
  - **Client**: Client apps or firmware are open source, while the hosted backend or hardware elements are closed source.
  - **—**: Closed source / proprietary.
- **Deployment**:
  - **Cloud**: Relies exclusively on third-party infrastructure.
  - **Hybrid**: Hosted cloud service and self-hostable option both available.
  - **Self Hosted**: Operated on infrastructure you control.
  - **Offline**: Local software, OS, firmware, or physical hardware with no mandatory cloud backend.
- **Platform**: Supported operating systems, browsers, or hardware interfaces.
- **Recommended**:
  - **Yes**: Vetted and personally recommended by Stop Snooping.
  - **No**: Explicitly not recommended due to privacy flaws, telemetry, data selling, or counterproductive risk.
  - **—**: Neutral / viable option depending on your needs.
- **Previous Breach**:
  - Discloses verified public security or privacy incidents (hover over the year badge for a factual summary). **Not an automatic disqualifier**—consider severity, whether zero-knowledge encryption protected user data, transparency, and how the provider remediated the issue.
