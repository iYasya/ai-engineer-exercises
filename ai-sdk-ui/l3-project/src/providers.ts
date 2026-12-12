import type { LanguageModel } from "ai";
import type { MessageUsage } from "./chat-store";

export type ProviderName = "anthropic" | "openai";

/** Prices are explicit inputs: look them up for the model you use; there is no default. */
export interface ModelPrice {
  /** USD per million input tokens. */
  inputPerMTok: number;
  /** USD per million output tokens. */
  outputPerMTok: number;
}

export interface ProviderConfig {
  provider: ProviderName;
  /** Model id for that provider, e.g. `claude-opus-5-5` for Anthropic. */
  model: string;
  price: ModelPrice;
}

/**
 * Reads the config from the environment (for example `LLM_PROVIDER`, `LLM_MODEL`, the two
 * prices). Throws a clear error for a missing or unknown value; no silent default provider.
 */
export function loadProviderConfig(env: Record<string, string | undefined>): ProviderConfig {
  throw new Error("not implemented");
}

/**
 * Returns the AI SDK model for the config. The only place that imports a provider package:
 * the chat handler and the UI never mention a provider.
 */
export function resolveModel(config: ProviderConfig): LanguageModel {
  throw new Error("not implemented");
}

/**
 * Converts the SDK's token usage for one assistant message into a `MessageUsage`.
 * Token counts the provider did not report (`undefined`) must not turn into `NaN`;
 * decide and document how they are treated. Cost is in micro-dollars, rounded.
 */
export function toMessageUsage(
  usage: { inputTokens: number | undefined; outputTokens: number | undefined },
  config: ProviderConfig,
): MessageUsage {
  throw new Error("not implemented");
}
