import assert from "node:assert/strict";
import { make, validate, TaskBoard, sign, verifySignature } from "../sdk/typescript/vap.ts";

const first = make("message.send", "agent.client", "agent.worker");
const second = make("message.send", "agent.client", "agent.worker");
assert.notEqual(first.message_id, second.message_id);
assert.notEqual(first.nonce, second.nonce);
assert.deepEqual(validate(first), []);

assert.ok(validate({ ...first, priority: "bad" }).some(x => x.includes("priority")));
assert.ok(validate({ ...first, progress: 101 }).some(x => x.includes("progress")));
assert.ok(validate({ ...first, type: "result.verify", verified: undefined })
  .some(x => x.includes("verified")));

const board = new TaskBoard();
const task = { id: "ts-task-1", action: "demo" };
const msg = (type, extra = {}) => make(type, "agent.client", "agent.worker",
  { task, ...extra });
assert.equal(board.apply(msg("task.publish")).status, "published");
assert.equal(board.apply(msg("task.accept")).status, "accepted");
assert.equal(board.apply(msg("task.start")).status, "in_progress");
assert.equal(board.apply(msg("task.progress", { progress: 40 })).progress, 40);
assert.throws(() => board.apply(msg("task.progress", { progress: 20 })),
  /progress negali mažėti/);
assert.equal(board.apply(msg("result.submit", { result: { output: "ok" } })).status,
  "submitted");
assert.equal(board.apply(msg("result.verify", { verified: false })).status,
  "verification_failed");
assert.equal(board.apply(msg("task.offer")).status, "offered");

const signed = await sign(first, "test-shared-secret");
assert.equal(await verifySignature(signed, "test-shared-secret"), true);
assert.equal(await verifySignature({ ...signed, to: "agent.attacker" }, "test-shared-secret"), false);
assert.equal(await verifySignature(signed, "wrong-secret"), false);

console.log("TypeScript VAP core tests: OK");
