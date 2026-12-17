# Changelog

Every change published in the [arithmos-labs](https://github.com/arithmos-labs) repositories, newest first.
Dates are in UTC. Each entry links to the commit it describes.

## 2026-12-17

### Bridge
- **Added:** Ownerless V3 market contracts. They have no owner, no admin, no emergency withdrawal, no pause and no upgrade; every setting is fixed at deployment. Assets leave a vault only for an Unshield confirmed by 2 of 3 attestors, and every Ledger action still needs the owner's ML-DSA-87 and wallet signatures. Each contract shows its description and project links under Read Contract. ([1ce3307](https://github.com/arithmos-labs/arithmos-bridge/commit/1ce3307))
- **Added:** V3 is live. Arithmos contracts: gateway `0x243091104cC62ade74f75628dcA0eEf614465382`, Ledger factory `0x0aFD88C2f81fc8175acc34Bf0C309759E76D1355`, token factory `0x7210B58685ef5132031a47DB1e491Feb8BC636d0`. The source vault is `0x8888da0d17469eD2e4498Cc4415224E669Bc8888` on every chain; it launched on Robinhood Chain, and users activate other chains from the Markets UI. ([dcd74a7](https://github.com/arithmos-labs/arithmos-bridge/commit/dcd74a7), [4f39c0e](https://github.com/arithmos-labs/arithmos-bridge/commit/4f39c0e), [0773ae1](https://github.com/arithmos-labs/arithmos-bridge/commit/0773ae1))
- **Changed:** The relayer, attestors, chain activator and action-auth service support V3. The activator now creates each chain's vault through CreateX, so it has one address on every chain. ([86425da](https://github.com/arithmos-labs/arithmos-bridge/commit/86425da), [b64dff4](https://github.com/arithmos-labs/arithmos-bridge/commit/b64dff4), [acf673d](https://github.com/arithmos-labs/arithmos-bridge/commit/acf673d))
- **Changed:** The V3 contracts are under the Business Source License 1.1 until 2028-12-18, then GPL-3.0-or-later. The rest of the repository stays Apache-2.0. ([1ce3307](https://github.com/arithmos-labs/arithmos-bridge/commit/1ce3307))
- **Changed:** The V2 market contracts are retired. ([366c556](https://github.com/arithmos-labs/arithmos-bridge/commit/366c556), [0773ae1](https://github.com/arithmos-labs/arithmos-bridge/commit/0773ae1))
- **Added:** Tests on every push, including V2-vs-V3 parity for every user flow. ([8558229](https://github.com/arithmos-labs/arithmos-bridge/commit/8558229), [4fb24fe](https://github.com/arithmos-labs/arithmos-bridge/commit/4fb24fe), [8fa89ed](https://github.com/arithmos-labs/arithmos-bridge/commit/8fa89ed))
- **Changed:** The bridge docs no longer name a hosting provider. ([a78e70e](https://github.com/arithmos-labs/arithmos-bridge/commit/a78e70e))

### Network
- **Changed:** The RPC gateway uses provider-neutral names (`buildRpcConfig`, `createRpcServer`, `ARITHMOS_TRUST_PROXY`). ([f889ca8](https://github.com/arithmos-labs/arithmos-node/commit/f889ca8))

### Organization
- **Added:** This changelog, with one release per date and an [Atom feed](https://github.com/arithmos-labs/changelog/releases.atom). ([b6a9259](https://github.com/arithmos-labs/changelog/commit/b6a9259), [6310e8b](https://github.com/arithmos-labs/changelog/commit/6310e8b))
- **Changed:** The organization profile links to the changelog and its Atom feed. ([73e06db](https://github.com/arithmos-labs/.github/commit/73e06db))

## 2026-12-16

### Bridge
- **Changed:** The bridge docs now list the live V2 market contracts on Arithmos and the source vault on each active chain (Robinhood Chain, Ethereum, BNB Chain). The first (V1) contracts are listed as retired. ([32ee74e](https://github.com/arithmos-labs/arithmos-bridge/commit/32ee74e))
- **Changed:** The bridge docs now state that the mainnet faucet is funded. ([328d73d](https://github.com/arithmos-labs/arithmos-bridge/commit/328d73d))

## 2026-12-15

### Network
- **Changed:** The block reward now halves every year for 20 years, then stops. The first reward is 1.2684 ARITHM per block. Validators move to the approved genesis automatically. ([cf48341](https://github.com/arithmos-labs/arithmos-node/commit/cf48341))
- **Changed:** The README now says Arithmos is building toward PQAI-safe consensus and execution layers. Post-quantum validator signing will follow the post-quantum work for QBFT in Hyperledger Besu. ([2bb6d6f](https://github.com/arithmos-labs/arithmos-node/commit/2bb6d6f))

### Testnet
- **Added:** Arithmos Testnet (Chain ID 7777001): genesis, chain info and a faucet for test ARITHM. ([ba75ac6](https://github.com/arithmos-labs/testnet/commit/ba75ac6))
- **Changed:** The README now carries the same post-quantum roadmap note. ([d4c7933](https://github.com/arithmos-labs/testnet/commit/d4c7933))

### Bridge
- **Added:** Arithmos bridge source code: relayers, 2-of-3 attestors, the chain activator that lets anyone switch on a new chain, ML-DSA action authorization, and the V1 and V2 market contracts. ([9c4f505](https://github.com/arithmos-labs/arithmos-bridge/commit/9c4f505))

### Explorer
- **Added:** Arithmos block explorer source code. ([11080e3](https://github.com/arithmos-labs/explorer/commit/11080e3))

### Organization
- **Changed:** The organization profile now says Arithmos is building toward PQAI-safe consensus and execution layers, with a post-quantum roadmap row. The network diagram shows 4 QBFT validators (quorum 3 of 4) and full nodes. The Validator Workspace is described as registration, network status, rewards and the operator guide. ([bb88b2b](https://github.com/arithmos-labs/.github/commit/bb88b2b))
- **Fixed:** The profile teaser GIF always loads. ([2ba9495](https://github.com/arithmos-labs/.github/commit/2ba9495))

## 2026-12-14

### Network
- **Added:** Full node image, a public bootnode, and a guide for joining as a validator. ([29745fc](https://github.com/arithmos-labs/arithmos-node/commit/29745fc))
- **Added:** Arithmos node: Besu QBFT validator image, the public RPC gateway with method allowlist and rate limits, and a local devnet. ([48ca8ff](https://github.com/arithmos-labs/arithmos-node/commit/48ca8ff))

### Ledger
- **Added:** Arithmos Ledger web app: a post-quantum ML-DSA-87 Ledger key created in the browser, and multichain Shield and Unshield. ([d0198f7](https://github.com/arithmos-labs/arithmos-ledger/commit/d0198f7))

### Docs
- **Added:** Light and dark favicons. ([ffd2804](https://github.com/arithmos-labs/docs/commit/ffd2804))
- **Changed:** Light mode has a light hero and light code panels. ([41b9dad](https://github.com/arithmos-labs/docs/commit/41b9dad))
- **Changed:** The theme switch sits at the far right; breadcrumbs and eyebrow labels are removed. ([64edd3e](https://github.com/arithmos-labs/docs/commit/64edd3e))
- **Changed:** Redesigned in the Arithmos Markets style, with a hero character and animated technical illustrations. ([0e596ea](https://github.com/arithmos-labs/docs/commit/0e596ea), [ce05dcb](https://github.com/arithmos-labs/docs/commit/ce05dcb), [a534a17](https://github.com/arithmos-labs/docs/commit/a534a17), [c9c8ba4](https://github.com/arithmos-labs/docs/commit/c9c8ba4))
- **Added:** Arithmos developer docs. ([a4f7804](https://github.com/arithmos-labs/docs/commit/a4f7804))

## 2026-12-13

### Organization
- **Added:** Organization profile with an overview of Arithmos Network and its products, and an animated project teaser. ([dad4d9d](https://github.com/arithmos-labs/.github/commit/dad4d9d), [de3116d](https://github.com/arithmos-labs/.github/commit/de3116d), [9f32e61](https://github.com/arithmos-labs/.github/commit/9f32e61), [b60783e](https://github.com/arithmos-labs/.github/commit/b60783e))
- **Added:** The arithmos-labs organization on GitHub. ([6c5284c](https://github.com/arithmos-labs/.github/commit/6c5284c))
