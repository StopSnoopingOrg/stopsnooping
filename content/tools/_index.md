---
title: "Tools & Recommended Providers"
description: "Vetted digital privacy tools, domain registrars, and encrypted providers evaluated against our 4-tier matrix."
---

An index of vetted tools and services evaluated against our 4-tier privacy and security matrix.

---

### <span id="domain-registrars">Domain Registrars</span>

| Provider | Tier | Anonymous | Open source | Deployment | Recommended | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **[Porkbun](https://porkbun.com/?ref=stopsnooping)** | T3 | — | — | Cloud | <span title="Recommended by Stop Snooping">Yes</span> | Free WHOIS privacy, at-cost renewals |
| **[Cloudflare](https://www.cloudflare.com/products/registrar/)** | T3 | — | — | Cloud | <span title="Recommended by Stop Snooping">Yes</span> | Zero markup wholesale domain pricing |
| **[Namecheap](https://www.namecheap.com/)** | T3 | — | — | Cloud | — | Established registrar with free privacy |
| **[Infomaniak](https://www.infomaniak.com/)** | T3 | — | — | Cloud | — | Swiss jurisdiction & EU privacy |
| **[Njalla](https://njal.la/)** | T4 | Yes | — | Cloud | — | Anonymous privacy-shield proxy |

---

### <span id="email-routing">Email Aliasing & Catch-All Routing</span>

| Provider | Tier | Anonymous | Open source | Deployment | Recommended | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **[Cloudflare](https://www.cloudflare.com/products/email-routing/)** | T3 | — | — | Cloud | <span title="Recommended by Stop Snooping">Yes</span> | Free custom domain catch-all forwarding |
| **[SimpleLogin](https://simplelogin.io/?ref=stopsnooping)** | T4 | Yes | Yes | Hybrid | <span title="Recommended by Stop Snooping">Yes</span> | Open-source, send & receive aliases, PGP |
| **[Addy.io](https://addy.io/)** | T4 | Yes | Yes | Hybrid | — | Open-source forwarding with GPG support |
| **Apple Hide My Email** | T2 | — | — | Cloud | — | Built into iOS/macOS, vendor-locked |

---

### <span id="encrypted-email">Encrypted Mailboxes</span>

| Provider | Tier | Anonymous | Open source | Deployment | Recommended | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **[Proton Mail](https://proton.me/mail?ref=stopsnooping)** | T4 | Yes | — | Cloud | <span title="Recommended by Stop Snooping">Yes</span> | Swiss zero-access PGP storage, custom domains |
| **[Tuta](https://tuta.com/)** | T4 | Yes | — | Cloud | <span title="Recommended by Stop Snooping">Yes</span> | German jurisdiction, post-quantum encryption |
| **[Mailbox.org](https://mailbox.org/)** | T4 | Yes | — | Cloud | — | Independent German privacy provider |
| **[Posteo](https://posteo.de/)** | T4 | Yes | — | Cloud | — | Green hosting, anonymous payment options |

---

### <span id="password-managers">Passwords & Authentication</span>

| Provider | Tier | Anonymous | Open source | Deployment | Recommended | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **[Bitwarden](https://bitwarden.com/?ref=stopsnooping)** | T4 | Yes | Yes | Hybrid | <span title="Recommended by Stop Snooping">Yes</span> | Open-source, audited, zero-knowledge vault |
| **[KeePassXC](https://keepassxc.org/)** | T4 | Yes | Yes | Offline | — | 100% offline local encrypted database |

---

### <span id="hardware-authentication">Hardware-based Authentication</span>

| Provider | Tier | Anonymous | Open source | Deployment | Recommended | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **[YubiKey](https://www.yubico.com/)** | T4 | — | — | Offline | — | FIDO2/WebAuthn hardware security keys |

---

###  Legend & Criteria

- **Tier**: What level of privacy or security the product or service provides:
    - **Exposed (T1)**: Bad - Not recommended.
    - **Basic (T2)**: Better than nothing - Not recommended.
    - **Advanced (T3)**: Good — Balance between convenience and effectiveness.
    - **Secure (T4)**: Best - Maximum privacy and security.
- **Anonymous**:
    - **Yes** if signup and payment can be completed fully anonymously without KYC (no phone/ID verification; accepts crypto or cash).
- **Open source**:
    - **Yes** if the full codebase (both client applications and server/backend) is open source.
- **Deployment**:
  - **Cloud**: Relies exclusively on third-party infrastructure.
  - **Hybrid**: Third-party and self-serve options available.
  - **Self Hosted**: No third-party dependency for usage or deployment.
  - **Offline**: Local software or physical hardware with zero network dependency.
- **Recommended**:
    - **Yes** if the provider is personally recommended by Stop Snooping.