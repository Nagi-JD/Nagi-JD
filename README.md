<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img src="assets/banner-dark.svg" alt="Saturn — security researcher: smart contracts (EVM, Solana) and web applications">
</picture>

<p align="center">
  <samp>I audit smart contracts on EVM and Solana, and break web applications.<br>
  Assumptions first, invariants second. Every finding ships with a failing test.</samp>
</p>

<p align="center">
  <a href="https://cantina.xyz/u/Nagi97K"><img src="https://img.shields.io/badge/Cantina-%40Nagi97K-1f6feb?style=flat-square&labelColor=0d1117" alt="Cantina"></a>
  <a href="https://hackenproof.com/hackers/saturndotbash"><img src="https://img.shields.io/badge/HackenProof-saturndotbash-2ea043?style=flat-square&labelColor=0d1117" alt="HackenProof"></a>
  <a href="https://github.com/Nagi-JD/audit-portfolio"><img src="https://img.shields.io/badge/write--ups-audit--portfolio-8957e5?style=flat-square&labelColor=0d1117" alt="Portfolio"></a>
</p>

---

## Disclosed

| Target | Sev | Class | Outcome |
|:--|:--|:--|:--|
| **Suzaku** | `CRITICAL` | intra-epoch validator stake inflation | confirmed & fixed — [suzaku-core#250](https://github.com/suzaku-network/suzaku-core/issues/250) |
| **Hyperbridge** | `HIGH` | handler storage poisoning from unprivileged EOA | reported · PoC |
| **AladdinDAO** f(x) v2 | `HIGH` | maker surplus-collateral capture on stale orders | reported · PoC |
| **ThunderPick** | `HIGH` | application-layer flaw (web2) | confirmed · hotfixed |
| **OnRe** | `—` | program owner-check weakness (solana) | private |

> [!NOTE]
> Private and NDA engagements aren't listed. Ask and I'll walk you through what I can share.

<details>
<summary><b>Methodology</b></summary>

<br>

| Step | Approach |
|:--|:--|
| **1** | **Invariants before code** — write what must never be true, in the protocol's vocabulary, before reading a single function |
| **2** | **Trust boundaries** — map every entry point to the weakest caller that can reach it; most Highs live where an author assumed a privileged caller |
| **3** | **State over time** — cross-epoch, cross-block, cross-chain; snapshots correct in isolation, wrong in sequence |
| **4** | **PoC or it didn't happen** — a finding is a failing test on the vulnerable commit that passes on the fix |

</details>

---

## Stack

```
evm       solidity · yul · foundry · slither
solana    rust · anchor · spl / token-2022
web       typescript · node · php · burp suite
```

---

## Open for work

Competitive and private audits (EVM / Solana), plus web application and API security.

KYC-verified on HackenProof — currently running **6 programs**:
`Bitkub #15` · `SuperEarn #39` · `Solv #49` · `Dexalot #63`

<p align="center">
  <b>Discord</b> <code>saturncitizen</code> &nbsp;·&nbsp; <b>Email</b> <code>saturnbashct@proton.me</code>
</p>
