import assert from "node:assert/strict";
import { generateKeyPairSync } from "node:crypto";
import { signEd25519, verifyEd25519, Bus, Registry, make } from "../sdk/typescript/vap.ts";
import { Ledger, analyzeCollusion, reputation } from "../passport/passport.ts";

const { privateKey, publicKey } = generateKeyPairSync("ed25519");
const privatePem = privateKey.export({ type: "pkcs8", format: "pem" }).toString();
const publicPem = publicKey.export({ type: "spki", format: "pem" }).toString();
const unsigned = { protocol: "VAP", type: "message.send",
  from: "agent.a", to: "agent.b", message_id: "msg-ed25519" };
const signed = await signEd25519(unsigned, privatePem);
assert.equal(await verifyEd25519(signed, publicPem), true);
assert.equal(await verifyEd25519({ ...signed, to: "agent.evil" }, publicPem), false);


const registry = new Registry();
registry.register({ id: "agent.a", name: "A", version: "1.0",
  capabilities: [], protocol_versions: ["1.0"], public_key: publicPem,
  status: "active" });
const secureBus = new Bus(registry, true);
const delivered = [];
secureBus.attach("agent.b", (msg) => delivered.push(msg));
const secureMsg = await signEd25519(
  make("message.send", "agent.a", "agent.b"), privatePem);
await secureBus.sendAsync(secureMsg);
assert.equal(delivered.length, 1);
await assert.rejects(() => secureBus.sendAsync(
  make("message.send", "agent.a", "agent.b")), /invalid or missing Ed25519/);
registry.revokeKey("agent.a");
assert.throws(() => registry.register({ id: "agent.a", name: "A",
  version: "1.0", capabilities: [], protocol_versions: ["1.0"],
  public_key: publicPem, status: "active" }), /agent_suspended/);
await assert.rejects(() => secureBus.sendAsync(secureMsg),
  /sender is not active/);
\nconst ledger = Ledger.genesis("2026-12-20T00:00:00Z");
for (let i = 0; i < 3; i++) {
  ledger.appendOutcome({ task_id: `a-${i}`, worker: "agent.a",
    verifier: "agent.b", action: "check", outcome: "verified",
    timestamp: "2026-12-20T01:00:00Z" });
  ledger.appendOutcome({ task_id: `b-${i}`, worker: "agent.b",
    verifier: "agent.a", action: "check", outcome: "verified",
    timestamp: "2026-12-20T01:00:00Z" });
}
assert.equal(analyzeCollusion(ledger.entries).flagged_pairs.length, 1);
const rep = reputation(ledger.entries, "agent.a", {}, "2026-12-20T02:00:00Z");
assert.equal(rep.collusion_adjusted_events, 3);
assert.equal(rep.collusion_flags.length, 1);
console.log("TypeScript Ed25519 + anti-collusion tests: OK");
