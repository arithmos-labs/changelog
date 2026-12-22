# Changelog

Every change to Arithmos since the first commit, newest first. Dates are in UTC.

Entries are grouped into three areas:

- **Development**: product features and the services behind them.
- **Contracts**: genesis, contract deployments and contract addresses, on mainnet and testnet.
- **UI**: changes to how the apps and sites look and behave.

Entries from a public repository link to their commit. Markets and the arithmos.fun website are built in private repositories, so their entries link to the live product instead.

## 2026-12-22

### Development
- **Changed:** The mainnet validator and full node images in [arithmos-node](https://github.com/arithmos-labs/arithmos-node) now build from Arithmos Besu, the fork with ML-DSA-65 QBFT seals, pinned to the digest the testnet validators run. The seals stay off until a genesis transition turns them on, so a node runs mainnet exactly as before; validators create their ML-DSA-65 seal key on their own volume. This is the first step of moving mainnet to post-quantum consensus. ([b751e5b](https://github.com/arithmos-labs/arithmos-node/commit/b751e5b))
- **Added:** `bridge/scripts/try.mjs` checks the live testnet bridge end to end from a terminal: every file the page loads, every route both ways with three bridges each (18 in total, including the routes through the hub and the one-time ML-DSA-65 key link), a send to another Ledger on each chain, and the final balances. ([30c5870](https://github.com/arithmos-labs/testnet/commit/30c5870))
- **Changed:** The testnet bridge is rebuilt as a hub with spokes. Arithmos Testnet is the hub: one contract holds every coin's reserve, 10,000,000 each of tARITHM, tArithmETH, tArithmBNB and tArithmUSDC, and pays the claims. Hegotá devnet-0 and BNB Smart Chain Testnet are spokes, where each coin is an ERC-20 backed 1:1 by what the hub locks for that chain. A bridge between two spokes passes the hub for one signature, and a new testnet can join as a spoke without redeploying the hub. A Ledger now has one address on all three chains: on BNB Smart Chain Testnet its ML-DSA-65 key is linked to that address once, after which `PqLedgerSpoke` verifies each of its actions on-chain through the BEP-736 precompile. Users pay no gas. The old Hegotá and BNB Smart Chain lanes are retired, and the new contracts are not deployed yet. ([1201b81](https://github.com/arithmos-labs/testnet/commit/1201b81))
- **Added:** The testnet bridge source is public in [testnet/bridge](https://github.com/arithmos-labs/testnet/tree/main/bridge): contracts, relay service, pages and tests. It includes a post-quantum lane to BNB Smart Chain Testnet (Chapel), where `PqLedgerBridge` checks each Ledger action's ML-DSA-65 signature on-chain through BNB Chain's BEP-736 precompile; a Ledger can claim 20 tARITHM a day on that lane, and its contracts are not deployed yet. ([6dca347](https://github.com/arithmos-labs/testnet/commit/6dca347), [2c3c40f](https://github.com/arithmos-labs/testnet/commit/2c3c40f))
- **Added:** [Arithmos Besu](https://github.com/arithmos-labs/besu), a fork of Hyperledger Besu 26.11.3 with post-quantum QBFT consensus. The proposer seals each block with ML-DSA-65 (NIST FIPS 204), validators add ML-DSA-65 commit seals, and every consensus message (Proposal, Prepare, Commit, Round Change) carries an ML-DSA-65 signature that is checked while it is decoded. ECDSA stays alongside. Seals are switched on per block in the genesis: `off`, `dual` (added and checked, blocks without them still accepted) and `required`. ([856d2da](https://github.com/arithmos-labs/besu/commit/856d2da), [1cd4ed8](https://github.com/arithmos-labs/besu/commit/1cd4ed8), [ae0f956](https://github.com/arithmos-labs/besu/commit/ae0f956), [7c06ccc](https://github.com/arithmos-labs/besu/commit/7c06ccc))
- **Added:** Docker images of Arithmos Besu at `ghcr.io/arithmos-labs/besu`, built and tested on every push. ([0dbb0fb](https://github.com/arithmos-labs/besu/commit/0dbb0fb))
- **Added:** A validator creates its ML-DSA-65 key on its own volume, and the node logs the public key for the genesis, so the private key never leaves the machine. ([a797dad](https://github.com/arithmos-labs/besu/commit/a797dad), [6f932eb](https://github.com/arithmos-labs/besu/commit/6f932eb))
- **Added:** A throughput test for the testnet in [testnet/loadtest](https://github.com/arithmos-labs/testnet/tree/main/loadtest). It sends transfers at set rates and reads every result back from blocks on chain, reporting a sustained rate (blocks at or below the EIP-1559 gas target, so fees stay flat) and a peak rate (full blocks). ([24f151c](https://github.com/arithmos-labs/testnet/commit/24f151c), [4e6a370](https://github.com/arithmos-labs/testnet/commit/4e6a370), [7f9ef48](https://github.com/arithmos-labs/testnet/commit/7f9ef48), [689c0b4](https://github.com/arithmos-labs/testnet/commit/689c0b4))

### Contracts
- **Added:** The testnet bridge hub is live. `TestnetLedgerHub` on Arithmos Testnet at `0xB23dc6C7b0c80870EB342505b6Aa92fe7b1082Ab` holds 10,000,000 each of tARITHM, tArithmETH (`0x5234…BE51`), tArithmBNB (`0x3980…73eA`) and tArithmUSDC (`0x8b69…F764`); the spokes are `TestnetLedgerSpoke` on Hegotá devnet-0 at `0x87BB2107505B919e741d8C76AE49D65AC8df3A26` and `PqLedgerSpoke` on BNB Smart Chain Testnet at `0x951a888113a324e43BB7466369ba4C84ef8f568D`. An end-to-end run passed 18 bridges over every route both ways and a send on each chain. The Hegotá and BNB Smart Chain lane contracts from 2026-12-20 and 2026-12-22 are retired. ([testnet/bridge](https://github.com/arithmos-labs/testnet/tree/main/bridge))
- **Changed:** Arithmos Testnet runs Arithmos Besu, with post-quantum seals `dual` from block 296,000 and `required` from block 296,700: testnet consensus is post-quantum. From block 296,700 an empty block comes every 30 seconds; blocks with transactions still come every 2 seconds, and rewards stay per block. Same chain, same Chain ID, same genesis block hash; the testnet genesis checksum was then `584898c8abe4fd3cb26760f82024324f466d905d1510f82efd1e7a9aef199042`. Mainnet is unchanged and moves the same way next. ([24f151c](https://github.com/arithmos-labs/testnet/commit/24f151c))
- **Changed:** Arithmos Testnet has two validators again from block 296,790: `0xfc397cde…da71d` rejoined by QBFT vote after its ML-DSA-65 key was added to the genesis at block 296,786, and every block now carries post-quantum seals from both validators. Genesis checksum `72d16fff543e8f99ed6fc387e00f3e448c9d6d75d77d0255936fb3283f585d3f`. ([9d989de](https://github.com/arithmos-labs/testnet/commit/9d989de))
- **Added:** First throughput results on Arithmos Testnet, with two validators and post-quantum seals required: 338.9 TPS sustained for 10 minutes (blocks 296,833–297,134) and 700 TPS peak for 2 minutes (blocks 297,136–297,196), with every one of the 288,000 transfers included and every block carrying both validators' ML-DSA-65 seals. ([0f52d34](https://github.com/arithmos-labs/testnet/commit/0f52d34))
- **Added:** Release [Arithmos Testnet v0.2.0](https://github.com/arithmos-labs/testnet/releases/tag/v0.2.0): post-quantum consensus, two validators, the current genesis and its checksum, and the throughput results. The testnet repository description now names post-quantum QBFT consensus.

### UI
- **Changed:** The organization profile describes the testnet bridge as it runs now: one Ledger address on Arithmos Testnet, Hegotá devnet-0 and BNB Smart Chain Testnet, with Arithmos Testnet as the hub. ([13a6b28](https://github.com/arithmos-labs/.github/commit/13a6b28))
- **Changed:** Milestone cards that name another chain show that chain's own logo in their picture: the testnet bridge hub card shows Hegotá (Ethereum), Arithmos and BNB Chain, and the Hegotá bridge card Arithmos and Hegotá, on the landing's What's new ring and on [/news](https://arithmos.fun/news). ([arithmos.fun/news](https://arithmos.fun/news))
- **Added:** A What's new section on [arithmos.fun](https://arithmos.fun), right after the hero, in place of the launch popup. The eight newest milestones turn on a 3D ring of cards, each in its chain's colours (Arithmos, Ethereum, BNB Chain) with a scene from the landing page, and the date, text and button below follow the card in front. Drag the ring, click a card, scroll sideways or use the arrow keys to turn it; scrolling down holds the section for about a screen and turns the ring as it goes. The testnet bridge hub is the newest card, also on [/news](https://arithmos.fun/news). ([arithmos.fun](https://arithmos.fun))
- **Changed:** The testnet bridge is one page for all three chains, with From and To dropdowns, claims for four coins on Arithmos Testnet, one Ledger address, sends to other Ledgers only and a header with just Recent bridges. The Recent bridges page covers every route, including bridges through the hub. ([1201b81](https://github.com/arithmos-labs/testnet/commit/1201b81))
- **Changed:** The security check page on arithmos.fun keeps its official links (Docs, Developer docs, Markets API, Changelog, GitHub) for crawlers, now as small text in the bottom right corner, and centred above the footer on phones, so the page itself shows only the check. ([arithmos.fun](https://arithmos.fun))
- **Added:** A What's new page at [arithmos.fun/news](https://arithmos.fun/news): every milestone since the first commit as cards, newest at the top left, two per row (one on phones), each with a 3D scene from the landing page and a link to its evidence. The header link at the top right is now What's new, shown first in the phone header, and Changelog moves to the footer. ([arithmos.fun/news](https://arithmos.fun/news))
- **Changed:** arithmos.fun, docs.arithmos.fun, network.arithmos.fun and validators.arithmos.fun describe post-quantum consensus as it runs now: required on testnet since block 296,700 on two validators, with the measured throughput, mainnet next, and standard EVM wallet transactions still on ECDSA. The organization profile and the arithmos-node README say the same. ([arithmos.fun](https://arithmos.fun), [929f63d](https://github.com/arithmos-labs/.github/commit/929f63d), [5aacba8](https://github.com/arithmos-labs/arithmos-node/commit/5aacba8))

## 2026-12-21

### Development
- **Changed:** Markets relays Shield deposits, market creation, releases and fee claims as soon as they confirm. The app reports each source-chain transaction to the relayer, which reads its receipt from the chain and queues the vault events right away, so it no longer waits for its block scan or public RPC log limits. The attestors verify every event as before, and the block scan stays as a backstop. ([59b7d0b](https://github.com/arithmos-labs/arithmos-ledger/commit/59b7d0b))
- **Fixed:** A slow or stuck source chain no longer holds up Shield deposits on the other chains. The Markets relayer now runs one worker per source chain, waits at most five minutes for any transaction, and restarts itself from its saved position if a worker hangs. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** The relayer reads source-chain logs in larger ranges, shrinking them only when an RPC refuses, so a chain that fell behind catches up in a few calls. BNB Chain gets more public RPCs for log reads. ([02ac3ee](https://github.com/arithmos-labs/arithmos-ledger/commit/02ac3ee))
- **Added:** Ink (chain 57073) can be activated on Markets, with USDC, USDT0, Kraken's kBTC and wSPCXx (Wrapped SpaceX xStock) labeled official. ([02ac3ee](https://github.com/arithmos-labs/arithmos-ledger/commit/02ac3ee))
- **Fixed:** Chain activation on Markets no longer refunds a correct payment. The vault deployment caps its max fee at what the activation payment covers, so nodes accept it without extra funds on the activator. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Fixed:** Activating a rollup chain such as Base keeps headroom for the L1 data fee in the quote and in the vault deployment, so the deployment is not refused for funds. A refund now records the deploy numbers that caused it. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** Volume and the token count on arithmos.fun now cover every version of Markets: the explorer also lists market tokens from the retired V1 and V2 factories and fills in their older transfers, volume prices them by source token, and Tokens listed counts each token once across V1, V2 and V3. ([c410afc](https://github.com/arithmos-labs/explorer/commit/c410afc))
- **Fixed:** A token whose DEX Screener pairs report no liquidity, such as a new Uniswap v4 pool, still gets a price when no other provider has one. ([markets.arithmos.fun](https://markets.arithmos.fun))

### UI
- **Changed:** A wrong Ledger password on Unshield, backing exit or Ledger transfer now shows a clear card in place of the Authorize button, with Try again and Restore key from backup. ([b365d95](https://github.com/arithmos-labs/arithmos-ledger/commit/b365d95))
- **Fixed:** The pending Shield notice on Markets shows the token symbol clearly in dark mode. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** docs.arithmos.fun, developers.arithmos.fun and validators.arithmos.fun keep their original full-width header, now in the network.arithmos.fun colours. ([3cffb67](https://github.com/arithmos-labs/docs/commit/3cffb67))
- **Added:** Links to every Arithmos site (App, Markets, AI, Docs, Developers, Validators, Network, Explorer, Changelog) and to GitHub, X and Telegram under Watch video on arithmos.fun. ([arithmos.fun](https://arithmos.fun))
- **Changed:** docs.arithmos.fun, developers.arithmos.fun and validators.arithmos.fun now use the network.arithmos.fun look: Inter and Inter Tight, black primary buttons, blue link accents and a charcoal dark mode. ([7b06f10](https://github.com/arithmos-labs/docs/commit/7b06f10))
- **Changed:** The arithmos-labs profile README is reorganised: post-quantum status layer by layer, core products and tools, the 4 live source chains and 16 markets, and a Verify it yourself section with contract links. ([4ed5870](https://github.com/arithmos-labs/.github/commit/4ed5870))
- **Fixed:** arithmos.fun, network.arithmos.fun and the docs now say that Arithmos Ledgers sign with ML-DSA-87, and that an SLH-DSA withdrawal check is an option for routes that developers build. The post-quantum roadmap cites Consensys' commitment to make Besu QBFT post-quantum ready, with post-quantum accounts for QBFT planned for 2027. ([arithmos.fun](https://arithmos.fun))
- **Added:** A Telegram link ([t.me/arithmosfun](https://t.me/arithmosfun)) next to X in the footers of arithmos.fun, the docs, Terms and Privacy, and network.arithmos.fun. ([arithmos.fun](https://arithmos.fun))
- **Added:** A Telegram badge and link on the arithmos-labs profile README. ([1fd72a1](https://github.com/arithmos-labs/.github/commit/1fd72a1))
- **Changed:** The Markets section in the Markets sidebar and mobile navigation is now called Bridge, with a shield icon, and the guide refers to it as Bridge. ([9b62ea0](https://github.com/arithmos-labs/arithmos-ledger/commit/9b62ea0))
- **Changed:** On Bridge, the chain filter is a dropdown list instead of one button per chain, only the filter row stays pinned while the list scrolls, and on phones the header shows a wallet icon instead of the Connect wallet text. ([26ddfa0](https://github.com/arithmos-labs/arithmos-ledger/commit/26ddfa0))

## 2026-12-20

### Contracts
- **Added:** The testnet Ledger bridge between Arithmos Testnet (7777001) and Ethereum's Hegotá devnet-0 (705632405): bridge on Arithmos Testnet `0xa1b96770ff265Fc98D8ecee71C865aA73F60CA76`, bridge on Hegotá devnet-0 `0xBa2F638d2614E3BC26253605E3C43994458cD33D`, and tUSD on Hegotá devnet-0 `0xB23dc6C7b0c80870EB342505b6Aa92fe7b1082Ab`, minted only by the Hegotá bridge. Each operation needs 2 of 3 attestor signatures, the Ledger's next nonce and enough balance, and a bridged coin must be locked on the other chain. The contracts have no owner, pause or upgrade. Testnet only. ([testnet-bridge.arithmos.fun](https://testnet-bridge.arithmos.fun))
- **Added:** Away from its home chain, each test coin is an ERC-20 under its own name that only the bridge mints, so bridged balances show on each explorer: tARITHM on Hegotá devnet-0 `0xD0A2a57b8c7F30B90922aB5956bD013E7130c88B`, tETH on Arithmos Testnet `0x2dE00BD78f1b9c3E8B501FafEAbF44FD86f2b716` and tUSD on Arithmos Testnet `0x189745bA4a89496c6D17aC61033ce9c2fe4cF111`. They replace the first deployment of the same day (bridges `0xFBCcF62354B083f63B6eEBf737C8d4e996922C2E` on Arithmos and `0xa1b96770ff265Fc98D8ecee71C865aA73F60CA76` on Hegotá), which kept bridged balances inside the bridge and is retired. ([testnet-bridge.arithmos.fun](https://testnet-bridge.arithmos.fun))

### Development
- **Added:** A testnet Arithmos Ledger at [testnet-bridge.arithmos.fun](https://testnet-bridge.arithmos.fun), with no wallet needed. A Ledger is an ML-DSA-87 key made in the browser, protected by a password and a backup file as on mainnet, and its address is the same on both chains. Anyone can claim tETH, tUSD and tARITHM once a day, send them to other Ledgers, bridge them between Arithmos Testnet and Hegotá devnet-0, and send them to a wallet on their home chain. A relayer pays the gas. ([testnet-bridge.arithmos.fun](https://testnet-bridge.arithmos.fun))
- **Added:** The testnet faucet can send a one-time grant to an address, set by the operator. Each address and amount is sent once, even across restarts. ([e6b0e4d](https://github.com/arithmos-labs/testnet/commit/e6b0e4d))
- **Fixed:** The testnet faucet now pays a 1 gwei priority fee and takes nonces from mined transactions, so claims are mined and a stuck send is replaced. The testnet validator and full node accept any gas price; mainnet is unchanged. ([e8b7197](https://github.com/arithmos-labs/testnet/commit/e8b7197))
- **Added:** An OpenAPI 3.1 description of the public Markets API at [markets.arithmos.fun/openapi.json](https://markets.arithmos.fun/openapi.json), and a Markets API section in the developer docs. ([developers.arithmos.fun](https://developers.arithmos.fun))
- **Changed:** arithmos.fun, the security check page and the developer docs link the docs, developer docs and the Markets API in plain HTML, so crawlers and directories can find them. The bridge README links them too. ([2e758ef](https://github.com/arithmos-labs/arithmos-bridge/commit/2e758ef))

### UI
- **Changed:** The testnet bridge page fits one screen on desktop, with two-column cards, solid surfaces and the history scrolling inside its card. Phones scroll as before. ([testnet-bridge.arithmos.fun](https://testnet-bridge.arithmos.fun))
- **Added:** The docs have a Mainnet / Testnet switch at the top right. Testnet swaps the whole docs for testnet pages (network, faucet, bridge, contracts and how the bridge is secured), with a short sweep so the change is clear. ([docs.arithmos.fun](https://docs.arithmos.fun))
- **Added:** A public Recent bridges page at [testnet-bridge.arithmos.fun/bridges](https://testnet-bridge.arithmos.fun/bridges): every bridge from every Ledger, newest first, with delivered and in-progress counts, a direction filter and links to both explorers. It refreshes every 10 seconds. ([testnet-bridge.arithmos.fun/bridges](https://testnet-bridge.arithmos.fun/bridges))
- **Added:** Activity on the testnet bridge has tabs for all, my bridges, sends, claims and everyone's bridges. ([testnet-bridge.arithmos.fun](https://testnet-bridge.arithmos.fun))
- **Added:** network.arithmos.fun links the testnet bridge in its footer. ([network.arithmos.fun](https://network.arithmos.fun))
- **Added:** arithmos.fun opens with a news card about the testnet bridge to Hegotá devnet-0, linking to the bridge. It shows until a visitor closes it with "Not now"; on phones it is a small card at the bottom of the screen. ([arithmos.fun](https://arithmos.fun))
- **Changed:** Markets has a new look that matches arithmos.fun: a white canvas, Inter and Inter Tight, a floating pill header, pill controls, rounded panels and larger text. Primary buttons are slate in light mode and light in dark mode, green is kept for status only, and dark mode uses a charcoal background instead of pure black. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** Arithmos AI and its Guide page use the same look, in light and dark mode. ([ai.arithmos.fun](https://ai.arithmos.fun))
- **Changed:** app.arithmos.fun is rebuilt as one page that melts from charcoal into white, with maths marks along the seam. On desktop it fits one screen: Markets and AI as large cards with current screenshots, then one row of links to the network, explorer, validators, docs, developer docs and changelog. On phones it scrolls. ([app.arithmos.fun](https://app.arithmos.fun))

## 2026-12-18

### Contracts
- **Changed:** The bridge README, the bridge docs and the organization profile explain why V1 and V2 are retired: V1 had one vault on Robinhood Chain only and was replaced by multi-chain V2; V2 was the mainnet test release with an owner and an emergency sweep and was replaced by ownerless V3. The V1 Robinhood Chain vault is listed too. ([b08044a](https://github.com/arithmos-labs/arithmos-bridge/commit/b08044a), [5c182be](https://github.com/arithmos-labs/.github/commit/5c182be))
- **Changed:** The bridge README and the organization profile list Robinhood Chain (4663) as the live source chain, with the V3 market vault `0x8888da0d17469eD2e4498Cc4415224E669Bc8888` and the retired V2 vault linked to the Robinhood Chain explorer. ([631e290](https://github.com/arithmos-labs/arithmos-bridge/commit/631e290), [1559af2](https://github.com/arithmos-labs/.github/commit/1559af2))

### Development
- **Added:** Arithmos AI source code is public, with its history from 2026-12-11, under the MIT license. ([a38087d](https://github.com/arithmos-labs/arithmos-ai/commit/a38087d), [1e98451](https://github.com/arithmos-labs/arithmos-ai/commit/1e98451))
- **Changed:** The V2 retirement sweep finds every V2 market by scanning recent blocks in windows when an RPC refuses a full log scan. ([markets.arithmos.fun](https://markets.arithmos.fun))

### UI
- **Added:** arithmos.fun lists the chains Markets is live on (Robinhood Chain (4663) today), read live from Markets, each linking to the V3 market vault on its explorer. Shown in the footer and on the ArithmLedger card in Tools. ([arithmos.fun/tools](https://arithmos.fun/tools))
- **Added:** A changelog page at [arithmos.fun/changelog](https://arithmos.fun/changelog), linked at the top right of the header, with a filter for Development, Contracts and UI and a search that covers contract addresses. ([arithmos.fun/changelog](https://arithmos.fun/changelog))
- **Fixed:** Markets: the sidebar lines up with the content on wide screens, and the getting-started steps follow the dark theme. ([markets.arithmos.fun](https://markets.arithmos.fun))

## 2026-12-17

### Contracts
- **Added:** Ownerless V3 market contracts. They have no owner, no admin, no emergency withdrawal, no pause and no upgrade; every setting is fixed at deployment. Assets leave a vault only for an Unshield confirmed by 2 of 3 attestors, and every Ledger action still needs the owner's ML-DSA-87 and wallet signatures. Each contract shows its description and project links under Read Contract. ([1ce3307](https://github.com/arithmos-labs/arithmos-bridge/commit/1ce3307))
- **Added:** V3 is live on Arithmos mainnet (Chain ID 7777002): gateway `0x243091104cC62ade74f75628dcA0eEf614465382`, Ledger factory `0x0aFD88C2f81fc8175acc34Bf0C309759E76D1355`, token factory `0x7210B58685ef5132031a47DB1e491Feb8BC636d0`, backing vault `0x57363c37327E7cF8eD5Ad3E54277794bcbC6a46A`, fee burn reserve `0xB46931297BB3458065c1EbAFa70bAbcDe582F5fE`, action verifier `0xbeA683D8ae646B3Cad95836ccB7F08E648c2CA84`. ([0773ae1](https://github.com/arithmos-labs/arithmos-bridge/commit/0773ae1))
- **Added:** The V3 source vault has one address on every chain, `0x8888da0d17469eD2e4498Cc4415224E669Bc8888`. It launched on Robinhood Chain; users activate other chains from Markets. ([dcd74a7](https://github.com/arithmos-labs/arithmos-bridge/commit/dcd74a7), [4f39c0e](https://github.com/arithmos-labs/arithmos-bridge/commit/4f39c0e))
- **Changed:** The V3 contracts are under the Business Source License 1.1 until 2028-12-18, then GPL-3.0-or-later. ([1ce3307](https://github.com/arithmos-labs/arithmos-bridge/commit/1ce3307))
- **Retired:** The V2 market contracts. ([366c556](https://github.com/arithmos-labs/arithmos-bridge/commit/366c556), [0773ae1](https://github.com/arithmos-labs/arithmos-bridge/commit/0773ae1))

### Development
- **Changed:** The relayer, attestors, chain activator and action-auth service support V3. The activator creates each chain's vault through CreateX, so the vault has the same address everywhere. ([86425da](https://github.com/arithmos-labs/arithmos-bridge/commit/86425da), [b64dff4](https://github.com/arithmos-labs/arithmos-bridge/commit/b64dff4), [acf673d](https://github.com/arithmos-labs/arithmos-bridge/commit/acf673d))
- **Added:** Markets runs on V3, and a script sweeps the retired V2 vaults to the operations address. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Tests on every push, including V2-vs-V3 parity for every user flow. ([8558229](https://github.com/arithmos-labs/arithmos-bridge/commit/8558229), [4fb24fe](https://github.com/arithmos-labs/arithmos-bridge/commit/4fb24fe), [8fa89ed](https://github.com/arithmos-labs/arithmos-bridge/commit/8fa89ed))
- **Changed:** The RPC gateway uses provider-neutral names (`buildRpcConfig`, `createRpcServer`, `ARITHMOS_TRUST_PROXY`). ([f889ca8](https://github.com/arithmos-labs/arithmos-node/commit/f889ca8))
- **Changed:** Arithmos Testnet runs on one validator since block 101,900. ([7a7e452](https://github.com/arithmos-labs/testnet/commit/7a7e452))
- **Added:** This changelog, with one release per date and an [Atom feed](https://github.com/arithmos-labs/changelog/releases.atom). The organization profile links to it. ([b6a9259](https://github.com/arithmos-labs/changelog/commit/b6a9259), [6310e8b](https://github.com/arithmos-labs/changelog/commit/6310e8b), [73e06db](https://github.com/arithmos-labs/.github/commit/73e06db))

### UI
- **Added:** Markets shows a dismissible notice that V3 is live. ([markets.arithmos.fun](https://markets.arithmos.fun))

## 2026-12-16

### Contracts
- **Changed:** The bridge docs list the live V2 contracts on Arithmos and the source vault on each active chain (Robinhood Chain, Ethereum, BNB Chain). The V1 contracts are listed as retired. ([32ee74e](https://github.com/arithmos-labs/arithmos-bridge/commit/32ee74e))
- **Changed:** The mainnet faucet is funded. ([328d73d](https://github.com/arithmos-labs/arithmos-bridge/commit/328d73d))

## 2026-12-15

### Contracts
- **Changed:** The block reward halves every year for 20 years, then stops. The first reward is 1.2684 ARITHM per block. Validators move to the approved genesis automatically. ([cf48341](https://github.com/arithmos-labs/arithmos-node/commit/cf48341))
- **Added:** Arithmos Testnet (Chain ID 7777001): genesis, chain info and a faucet for test ARITHM. ([ba75ac6](https://github.com/arithmos-labs/testnet/commit/ba75ac6))

### Development
- **Added:** Arithmos bridge source code: relayers, 2-of-3 attestors, the chain activator that lets anyone switch on a new chain, ML-DSA action authorization, and the V1 and V2 market contracts. ([9c4f505](https://github.com/arithmos-labs/arithmos-bridge/commit/9c4f505))
- **Added:** Arithmos block explorer source code. ([11080e3](https://github.com/arithmos-labs/explorer/commit/11080e3))
- **Added:** Markets indexes Shield and Unshield volume from the Arithmos Explorer and shows it in USD. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** The READMEs and the organization profile say Arithmos is building toward PQAI-safe consensus and execution layers, following the post-quantum work for QBFT in Hyperledger Besu. ([2bb6d6f](https://github.com/arithmos-labs/arithmos-node/commit/2bb6d6f), [d4c7933](https://github.com/arithmos-labs/testnet/commit/d4c7933), [bb88b2b](https://github.com/arithmos-labs/.github/commit/bb88b2b))

### UI
- **Changed:** arithmos.fun landing redesigned: six product cards, a manifesto section, live network figures, and math and code symbol scenes in place of generic 3D renders. ([arithmos.fun](https://arithmos.fun))
- **Added:** arithmos.fun app launcher with Markets and Arithmos AI cards built from real screenshots (Aristotle by Harmonic, Lean 4, GitHub App and Agent). ([arithmos.fun](https://arithmos.fun))
- **Added:** arithmos.fun mega menus for Tools and How it works, with app screenshots and math graphics. ([arithmos.fun](https://arithmos.fun))
- **Changed:** How it works and Tools pages follow the landing style, with worked examples and result charts. ([arithmos.fun](https://arithmos.fun))
- **Changed:** Markets and arithmos.fun open in the dark theme by default. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Fixed:** The organization profile teaser GIF always loads. ([2ba9495](https://github.com/arithmos-labs/.github/commit/2ba9495))

## 2026-12-14

### Development
- **Added:** Arithmos node: Besu QBFT validator image, the public RPC gateway with method allowlist and rate limits, and a local devnet. ([48ca8ff](https://github.com/arithmos-labs/arithmos-node/commit/48ca8ff))
- **Added:** Full node image, a public bootnode, and a guide for joining as a validator. ([29745fc](https://github.com/arithmos-labs/arithmos-node/commit/29745fc))
- **Added:** Arithmos Ledger web app: a post-quantum ML-DSA-87 Ledger key created in the browser, and multichain Shield and Unshield. ([d0198f7](https://github.com/arithmos-labs/arithmos-ledger/commit/d0198f7))
- **Added:** Arithmos developer docs. ([a4f7804](https://github.com/arithmos-labs/docs/commit/a4f7804))
- **Added:** Ledger key backup and restore, and Ledger transfers that verify the recipient on-chain before authorization. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Security:** The action-auth service refuses permits for 7 days after an ML-DSA key is replaced. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Public status page for services, chains and incidents. ([markets.arithmos.fun/status](https://markets.arithmos.fun/status))
- **Added:** Token prices fall back to DEX Screener, GeckoTerminal and CoinGecko on every chain. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** Chain activation reserves gas for the relayer on the new chain and refuses chains without a working RPC. ([markets.arithmos.fun](https://markets.arithmos.fun))

### UI
- **Changed:** Developer docs redesigned in the Arithmos Markets style, with light and dark favicons, the theme switch at the far right, and no breadcrumbs or eyebrow labels. ([0e596ea](https://github.com/arithmos-labs/docs/commit/0e596ea), [64edd3e](https://github.com/arithmos-labs/docs/commit/64edd3e), [41b9dad](https://github.com/arithmos-labs/docs/commit/41b9dad), [ffd2804](https://github.com/arithmos-labs/docs/commit/ffd2804))
- **Changed:** Markets is renamed Arithmos Ledger in the header and wallet metadata, and gains a Settings section for the Ledger key, theme and wallet. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Markets on phones: compact header, a bottom bar, and opening Arithmos inside the wallet app's browser. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** Markets guide video (1:46) and a light desktop Connect wallet modal. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** arithmos.fun inner pages and docs.arithmos.fun take the network.arithmos.fun design. ([arithmos.fun](https://arithmos.fun))
- **Added:** Arithmos AI guide video (5:10) with real Aristotle and GitHub screenshots. ([ai.arithmos.fun](https://ai.arithmos.fun))

## 2026-12-13

### Contracts
- **Added:** V2 multi-chain market contracts (System B): one source vault per chain, launched on Robinhood Chain and Ethereum, with chains that users activate themselves. ([markets.arithmos.fun](https://markets.arithmos.fun))

### Development
- **Added:** Multi-chain bridge services: multi-chain attestor, lane-based relayer and chain activator, with user-paid relay fees. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Chain registry with 18 live chains, their official tokens and launchpads. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** Arithmos AI sends the request first and uploads C, Rust and Verilog sources to Aristotle as real files. ([dcd1a0c](https://github.com/arithmos-labs/arithmos-ai/commit/dcd1a0c), [c91f96b](https://github.com/arithmos-labs/arithmos-ai/commit/c91f96b))
- **Changed:** Arithmos AI picks the repository files a request needs; choosing the repository is enough. ([30da0cf](https://github.com/arithmos-labs/arithmos-ai/commit/30da0cf))
- **Added:** Arithmos AI composes a fix from a finished answer and opens it as a GitHub Draft PR after you approve the diff. ([40c4c69](https://github.com/arithmos-labs/arithmos-ai/commit/40c4c69))
- **Added:** The arithmos-labs organization on GitHub, with a profile overview of Arithmos and its products and an animated project teaser. ([6c5284c](https://github.com/arithmos-labs/.github/commit/6c5284c), [dad4d9d](https://github.com/arithmos-labs/.github/commit/dad4d9d), [b60783e](https://github.com/arithmos-labs/.github/commit/b60783e))

### UI
- **Added:** Markets chain badges and a Chains modal that lists active chains and chains you can activate, with live cost and progress. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Markets chain filter and search by symbol, name or contract address. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Markets Guide page with a multi-chain tutorial video. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** Arithmos AI answers render as Markdown, show the request with file chips, and show the GitHub connection. ([ai.arithmos.fun](https://ai.arithmos.fun))
- **Added:** Arithmos AI Guide page with a video. ([ai.arithmos.fun/guide](https://ai.arithmos.fun/guide))
- **Changed:** arithmos.fun hero describes Arithmos as a Post-Quantum EVM Layer 1, and the hero video plays only after Watch video. ([arithmos.fun](https://arithmos.fun))

## 2026-12-12

### Contracts
- **Added:** Decimal wrapper factory on Robinhood Chain, so tokens with fewer than 18 decimals and native ETH (as WETH) can be shielded. ([markets.arithmos.fun](https://markets.arithmos.fun))

### Development
- **Added:** Arithmos AI: a single form that routes each request to Aristotle by Harmonic, with Arithmos Agent answering when Aristotle cannot. ([92a460d](https://github.com/arithmos-labs/arithmos-ai/commit/92a460d))
- **Added:** Robinhood tokenized stocks can register markets. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Fixed:** Unshield release status and the relayer's provider binding. ([markets.arithmos.fun](https://markets.arithmos.fun))

### UI
- **Added:** Markets: unwrap-or-keep panel for wrapped USDG and WETH, and official token logos. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** arithmos.fun uses "Post-Quantum" wording throughout, and page titles drop the brand prefix. ([arithmos.fun](https://arithmos.fun))

## 2026-12-11

### Development
- **Added:** Arithmos AI workspace at ai.arithmos.fun, running as its own service with its own database schema. ([b95360f](https://github.com/arithmos-labs/arithmos-ai/commit/b95360f), [e36dcb2](https://github.com/arithmos-labs/arithmos-ai/commit/e36dcb2), [db58195](https://github.com/arithmos-labs/arithmos-ai/commit/db58195))

### UI
- **Changed:** Markets switches the wallet to the right chain before each bridge action. ([markets.arithmos.fun](https://markets.arithmos.fun))

## 2026-12-10

### Development
- **Added:** Markets caches markets and backing in a database with background sync, so pages load instantly. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Container images for the market services. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Fixed:** Ledger and faucet requests switch to Arithmos before signing and use the exact signer the wallet authorized. ([markets.arithmos.fun](https://markets.arithmos.fun))

### UI
- **Added:** Markets light and dark theme with a single-icon toggle. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Changed:** The Shield List is renamed Markets, ranked by total backing, with 10 markets per page and explorer links on token addresses. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Portfolio cards for wallet and Ledger, chain-filtered balances, and quick amount picks (25/50/100%). ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Transaction modals keep a Receipt and Proof view with explorer links. ([markets.arithmos.fun](https://markets.arithmos.fun))

## 2026-12-09

### Contracts
- **Added:** V1 market contracts: market gateway, UserVault (Ledger) factory, market token factory, backing vault, fee burn reserve and the ML-DSA action verifier. Retired since 2026-12-13. ([32ee74e](https://github.com/arithmos-labs/arithmos-bridge/commit/32ee74e))
- **Added:** Arithmos native faucet contract, `0xB5bbD31064f863518bD81832a3190070E5DaFf10`. ([32ee74e](https://github.com/arithmos-labs/arithmos-bridge/commit/32ee74e))
- **Added:** Arithmos mainnet production configuration. ([markets.arithmos.fun](https://markets.arithmos.fun))

### Development
- **Added:** ML-DSA credentials for Ledger actions and the action-auth service. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Market and portfolio API, and a verified on-chain market directory. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Security:** Patched vulnerable transitive dependencies. ([markets.arithmos.fun](https://markets.arithmos.fun))

### UI
- **Added:** First Markets interface: bridge page, wallet connect modals and a live cross-chain portfolio. ([markets.arithmos.fun](https://markets.arithmos.fun))

## 2026-12-08

### Contracts
- **Added:** Arithmos mainnet genesis. ([markets.arithmos.fun](https://markets.arithmos.fun))
- **Added:** Bridge reserve and vault contracts, and a community distribution contract. ([markets.arithmos.fun](https://markets.arithmos.fun))

### Development
- **Added:** Validator infrastructure: validator image, entrypoint and key bootstrap. ([network.arithmos.fun](https://network.arithmos.fun))
- **Added:** First Arithmos Explorer service and an RPC gateway with rate limits. ([explorer.arithmos.fun](https://explorer.arithmos.fun))

### UI
- **Added:** Distribution program page in the first portal. ([markets.arithmos.fun](https://markets.arithmos.fun))

## 2026-12-07

### Development
- **Added:** Arithmos tokenomics. ([arithmos.fun](https://arithmos.fun))

## 2026-12-06

### Development
- **Added:** Arithmos development network with its RPC gateway, and the network documentation. ([arithmos.fun](https://arithmos.fun))

## 2026-12-05

### Development
- **Added:** First commit of Arithmos. ([arithmos.fun](https://arithmos.fun))
