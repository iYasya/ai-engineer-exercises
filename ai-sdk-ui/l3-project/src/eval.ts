import type { LanguageModel, ToolSet } from "ai";

/** One tool-selection case: a user request and the tool the model should pick first. */
export interface EvalCase {
  id: string;
  prompt: string;
  /** Expected tool name, or `null` when the model should answer without a tool. */
  expectedTool: string | null;
  /** `true` for adversarial cases: ambiguous, off-topic, or asking for something not permitted. */
  hard?: boolean;
}

export interface EvalCaseResult {
  caseId: string;
  expectedTool: string | null;
  actualTool: string | null;
  passed: boolean;
}

export interface EvalReport {
  results: EvalCaseResult[];
  passRate: number;
}

/** The eval set: 30+ cases covering every tool, no-tool answers and hard cases. */
export const EVAL_CASES: EvalCase[] = [];

/**
 * Runs each case against `model` with `tools` (the real definitions from `createTools`, built over
 * a `FakeOpsData`) and records the first tool call (stop after one step: the eval checks the
 * choice, it does not execute tools). Mutating tools must not run. One failing case never aborts
 * the run.
 */
export async function runToolSelectionEval(
  model: LanguageModel,
  tools: ToolSet,
  cases: EvalCase[],
): Promise<EvalReport> {
  throw new Error("not implemented");
}
