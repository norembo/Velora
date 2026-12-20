// VAP scenarijus TypeScript. Paleidimas: node --experimental-strip-types examples/agent_scenario.ts
import { Agent, Bus } from "../sdk/typescript/vap.ts";

const bus = new Bus();
const worker = new Agent("agent.worker", "Worker", ["translate"], bus);
worker.on("translate", () => "Uloseta emuta");
const client = new Agent("agent.client", "Client", [], bus);

console.log("1. Discover:", client.discover("translate").map(a => a.id));
client.send("task.offer", "agent.worker", { task: {
  id: "task-001", action: "translate", input: "Hello world",
  input_language: "en", output_language: "velora",
  verification_criteria: ["output is VELORA text"] } });
for (const m of client.inbox)
  console.log("2-5.", m.type, JSON.stringify(m.result ?? {}));
const verified = client.inbox[client.inbox.length - 1].result?.output === "Uloseta emuta";
client.send("result.verify", "agent.worker", { verified,
  task: { id: "task-001", action: "translate" } });
console.log("6. Verified:", verified);
