# QuietRPC — BNB Chain RPC through the Nym mixnet

**BNB Chain Privacy Hackathon · Nym track ("Network Privacy for Wallets, Apps and Agents")**

## Problem
Every wallet/dApp/agent talks to an RPC node. That node sees your IP, your timing, and every
address you query — enough to profile a user across sessions. TLS hides content, not metadata.

## Solution
QuietRPC routes the exact same JSON-RPC calls through the **Nym mixnet** with
`@nymproject/mix-fetch` (`setupMixTunnel()` + `mixFetch`), a drop-in `fetch` replacement.
The RPC node sees a mixnet exit gateway, never the user. DNS resolves at the exit (socks5h-style),
packets are Sphinx-encrypted, shuffled and delayed by mix nodes, with cover traffic.

## Routing evidence (measured 18 Dec 2026, see `evidence/routing-test-20261218.md`)
| Measurement | Result |
|---|---|
| Tunnel setup (gateway registration + IPR auto-discovery, 641 candidates) | 25,116 ms |
| Direct egress IP | 87.81.244.76 |
| **Mixnet exit IP** seen by api.ipify.org | **128.127.180.97** |
| BSC testnet `eth_blockNumber` via mixnet | 200 · `0x8e2de4f` · 15,782 ms |
| BSC mainnet `eth_chainId` via mixnet | 200 · `0x38` (56) · 7,752 ms |

Coverage in the live demo: 3/3 probes (exit IP, BSC testnet RPC, BSC mainnet RPC) routed.
Latency is seconds — that is the mixing delay, stated honestly in the UI. Read-only RPC only;
no funds, no signing.

## Run
```bash
npm install
npm start          # dashboard on :3000 — probe direct vs mixnet in your browser
node test-mix.mjs  # headless routing proof (tunnel + BSC RPC via mixnet)
npm test           # app tests
```
In the browser the tunnel runs client-side (WASM worker via esm.sh CDN), so judges' own
traffic is what gets routed — the evidence panel compares the IP a server sees direct vs mixnet.

## Architecture
```mermaid
flowchart LR
  A[Wallet / dApp / Agent] -->|JSON-RPC via mixFetch| B[Nym gateway]
  B --> C[Mix nodes x3<br/>shuffle + delay + cover]
  C --> D[Exit gateway / IPR]
  D -->|exit IP only| E[BNB Chain RPC]
  E --> D --> C --> B --> A
```

## Honest limits
- First tunnel setup ~25 s; per-request latency 8–16 s measured. Fine for balance checks,
  portfolio reads and agent queries; not for MEV.
- Gateway/IPR choice is auto-discovered and random; a bad draw can time out — retry.
- The standalone `nym-socks5-client` binary path was also tested; in our container its gateway
  websocket could not be proxied (TUN/netns not permitted), so mix-fetch is the shipped path.
  The same tunnel unlocks mix-websocket for subscriptions.
