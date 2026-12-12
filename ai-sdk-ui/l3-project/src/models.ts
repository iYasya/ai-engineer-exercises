/** Shared domain types of the operations assistant. */

export type Role = "viewer" | "operator" | "admin";

/** The authenticated user a chat request runs as. Comes from the session, never from the model. */
export interface Actor {
  userId: string;
  role: Role;
}

export interface Order {
  id: string;
  customerName: string;
  status: "pending" | "paid" | "shipped" | "delivered" | "cancelled";
  /** Total in minor units (cents). */
  totalCents: number;
}

export interface DocSnippet {
  id: string;
  title: string;
  text: string;
}

export interface SentEmail {
  to: string;
  subject: string;
  body: string;
  sentBy: string;
}
