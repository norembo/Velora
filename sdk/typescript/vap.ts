// VAP 1.0 — TypeScript SDK
export type VapType =
  | "ping" | "pong" | "capability.query" | "capability.response"
  | "task.offer" | "task.accept" | "task.reject" | "task.progress"
  | "task.result" | "task.error" | "task.cancel";

export interface VapTask {
  id: string;
  action: string;
  input?: unknown;
  input_language?: string;
  output_language?: string;
  output_format?: string;
  context?: Record<string, unknown>;
  constraints?: Record<string, unknown>;
}

export interface VapMessage {
  protocol: "VAP";
  version: "1.0";
  message_id: string;
  type: VapType;
  from: string;
  to: string;
  reply_to?: string | null;
  timestamp?: string | null;
  deadline?: string | null;
  priority?: "low" | "normal" | "high" | "urgent";
  language?: string;
  task?: VapTask;
  result?: { output?: unknown; output_format?: string; confidence?: number };
  error?: { code: string; message: string; retryable?: boolean };
  progress?: number;
  capabilities?: string[];
  signature?: string | null;
}

const TYPES = new Set<string>([
  "ping","pong","capability.query","capability.response","task.offer",
  "task.accept","task.reject","task.progress","task.result","task.error","task.cancel",
]);

export function validate(msg: Partial<VapMessage>): string[] {
  const errors: string[] = [];
  if (msg.protocol !== "VAP") errors.push("protocol turi būti VAP");
  if (msg.version !== "1.0") errors.push("version turi būti 1.0");
  for (const f of ["message_id","type","from","to"] as const)
    if (!msg[f]) errors.push(`trūksta ${f}`);
  if (msg.type && !TYPES.has(msg.type)) errors.push(`nežinomas type: ${msg.type}`);
  for (const f of ["from","to"] as const)
    if (msg[f] && !/^agent\.[a-z0-9_-]+$/.test(msg[f]!))
      errors.push(`${f} formatas: agent.<vardas>`);
  if (msg.type === "task.offer" && (!msg.task?.id || !msg.task?.action))
    errors.push("task.offer reikia task.id ir task.action");
  if (msg.type === "task.result" && !msg.result) errors.push("task.result reikia result");
  if (msg.type === "task.error" && (!msg.error?.code || !msg.error?.message))
    errors.push("task.error reikia error.code ir error.message");
  return errors;
}

export function make(type: VapType, from: string, to: string,
                     extra: Partial<VapMessage> = {}): VapMessage {
  return {
    protocol: "VAP", version: "1.0",
    message_id: `msg-${Math.random().toString(16).slice(2, 10)}`,
    type, from, to, timestamp: new Date().toISOString(), ...extra,
  };
}
