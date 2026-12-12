import type { UIMessage } from "ai";
import type { Pool } from "pg";

export interface MessageUsage {
  inputTokens: number;
  outputTokens: number;
  /** Cost in micro-dollars (1e-6 USD), computed from `ModelPrice`. */
  costMicros: number;
  model: string;
}

export interface StoredChat {
  id: string;
  userId: string;
  messages: UIMessage[];
  /** Usage by message id (assistant messages only). */
  usage: Record<string, MessageUsage>;
}

/** Where chats live. Real implementation: PostgreSQL. Tests use `InMemoryChatStore`. */
export interface ChatStore {
  /** Returns the chat, or `null` if it does not exist or belongs to another user. */
  load(chatId: string, userId: string): Promise<StoredChat | null>;
  /** Creates or replaces the messages of a chat. Never lets one user overwrite another's chat. */
  save(chatId: string, userId: string, messages: UIMessage[]): Promise<void>;
  recordUsage(chatId: string, messageId: string, usage: MessageUsage): Promise<void>;
}

/** Working in-memory store (test infrastructure). */
export class InMemoryChatStore implements ChatStore {
  private chats = new Map<string, StoredChat>();

  async load(chatId: string, userId: string): Promise<StoredChat | null> {
    const chat = this.chats.get(chatId);
    return chat && chat.userId === userId ? structuredClone(chat) : null;
  }

  async save(chatId: string, userId: string, messages: UIMessage[]): Promise<void> {
    const existing = this.chats.get(chatId);
    if (existing && existing.userId !== userId) throw new Error("chat belongs to another user");
    this.chats.set(chatId, {
      id: chatId,
      userId,
      messages: structuredClone(messages),
      usage: existing?.usage ?? {},
    });
  }

  async recordUsage(chatId: string, messageId: string, usage: MessageUsage): Promise<void> {
    const chat = this.chats.get(chatId);
    if (!chat) throw new Error(`unknown chat ${chatId}`);
    chat.usage[messageId] = usage;
  }
}

/**
 * The PostgreSQL implementation of `ChatStore` (schema in `db/schema.sql`).
 * Exercised by `tests/integration`, which needs a database and is not part of `npm test`.
 */
export class PostgresChatStore implements ChatStore {
  /** One `pg` Pool per process (built from `DATABASE_URL` in the route); queries are parameterised. */
  constructor(readonly pool: Pool) {}

  load(chatId: string, userId: string): Promise<StoredChat | null> {
    throw new Error("not implemented");
  }

  save(chatId: string, userId: string, messages: UIMessage[]): Promise<void> {
    throw new Error("not implemented");
  }

  recordUsage(chatId: string, messageId: string, usage: MessageUsage): Promise<void> {
    throw new Error("not implemented");
  }
}
