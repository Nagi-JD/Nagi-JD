<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fixes-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/fixes-light.svg">
  <img src="assets/fixes-light.svg" width="100%" alt="Saturn, independent smart contract security researcher. Critical findings fixed upstream: Superfluid (400,000 SUP bounty), Suzaku (PR #251), Snapshot (PR #302).">
</picture>

Independent smart contract and protocol security researcher (EVM, Solana, plus the off-chain code around them: indexers, leaders, keepers, wallets, APIs). Three Criticals fixed in public code (Superfluid, Suzaku, Snapshot), one of them paid 400,000 SUP.

### Highlights

- **Superfluid:** GDAv1 liquidated distribution flows that did not exist, which drained the reward account and minted unbacked Super Tokens. Reproduced on the bytecode deployed on Base. 400,000 SUP bounty. [Case study](https://github.com/Nagi-JD/audit-portfolio/tree/main/superfluid)
- **Suzaku:** an operator could raise validator weights within one epoch, past its collateral. Critical, fixed in [PR #251](https://github.com/suzaku-network/suzaku-core/pull/251). [Case study](https://github.com/Nagi-JD/audit-portfolio/tree/main/suzaku)
- **ZooBC:** one free transaction stopped block production network-wide. Critical, fixed in node 0.6.2.
- **Snapshot:** forgeable webhook tokens, chained with an unauthenticated SSRF into the internal network. Critical, fixed in [PR #302](https://github.com/snapshot-labs/snapshot-webhook/pull/302).

### Bounties and disclosures

| Date | Protocol | Finding | Severity | Outcome | Evidence |
|---|---|---|---|---|---|
| 2026-09 | Superfluid | GDAv1 liquidates a flow that was never created (unbacked mint) | Critical | 400,000 SUP | [fix](https://github.com/superfluid-org/protocol-monorepo/blob/dev/packages/ethereum-contracts/contracts/agreements/gdav1/GeneralDistributionAgreementV1.sol) · [write-up](https://github.com/Nagi-JD/audit-portfolio/tree/main/superfluid) |
| 2026-04 | Suzaku | Stake inflation within one epoch | Critical | fixed | [#250](https://github.com/suzaku-network/suzaku-core/issues/250) · [PR #251](https://github.com/suzaku-network/suzaku-core/pull/251) · [write-up](https://github.com/Nagi-JD/audit-portfolio/tree/main/suzaku) |
| 2026-11 | ZooBC | Liveness halt through a poisoned transaction | Critical | fixed in 0.6.2 | private audit |
| 2026-08 | Snapshot | Webhook token forgery + SSRF | Critical | fixed | [PR #302](https://github.com/snapshot-labs/snapshot-webhook/pull/302) |
| 2026-12 | Tacit | Block-leader seat capture | griefing (team's rating) | fixed, bounty credited | private |
| 2026-12 | Tacit | Governance index trusts calldata over the verified call (one note votes twice) | [TO FILL] | fixed | [41f2719](https://github.com/z0r0z/tacit/commit/41f2719b62fc6f59c8529f8664432f6e5be1eee3) |
| [TO FILL] | Hyperbridge | Handler storage poisoned by an unprivileged account | High | fixed | [write-up](https://github.com/Nagi-JD/audit-portfolio/tree/main/hyperbridge) |
| [TO FILL] | Fluid | SSRF through `rpcUrl` (internal network, secret header leak) | High | fixed | private |
| 2026-10 | Rainbet | RabbitMQ exposed to the internet, Erlang distribution port open | High | fixed | private |
| [TO FILL] | ThunderPick | Application-layer flaw (web) | High | fixed, bounty paid | private |
| 2026-11 | Bucket Protocol | [TO FILL] | [TO FILL] | fixed | HackenProof |

### Private audits

| Date | Client | Scope | Report |
|---|---|---|---|
| 2026-08 | Tower Exchange | Black box: web, API, RPC, AI services, contract integration | [team's remediation report](https://github.com/Nagi-JD/audit-portfolio/tree/main/tower-exchange) |
| 2026-11 | ZooBC | Node 0.6.1 (C++), wallet, bridge | private |

### Working with me

For new clients I work on contingency. You pay only if I find a confirmed Critical or High, delivered with a test that fails on your commit and passes on the fix. The scope is a frozen commit with a fixed window, and severity follows [Immunefi v2.3](https://immunefi.com/immunefi-vulnerability-severity-classification-system-v2-3/), with a third party named in advance if we disagree. Mediums and Lows are reported at no charge. Disclosure stays private until the fix, and I publish only with your agreement.

Discord `saturncitizen` · `saturnbashct@proton.me` · [Cantina](https://cantina.xyz/u/Nagi97K) · [HackenProof](https://hackenproof.com/hackers/saturndotbash)
