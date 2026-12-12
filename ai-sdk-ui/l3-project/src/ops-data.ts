/**
 * An in-memory stand-in for the operations backend (orders, documents, outbound mail).
 * Test infrastructure, already working: extend the seed data as your scenarios need.
 */
import type { DocSnippet, Order, SentEmail } from "./models";

export interface OpsData {
  listOrders(filter: { status?: Order["status"]; limit: number }): Promise<Order[]>;
  searchDocs(query: string, limit: number): Promise<DocSnippet[]>;
  /** Performs the side effect. Callers must have checked permissions and approval first. */
  sendEmail(email: SentEmail): Promise<{ messageId: string }>;
  cancelOrder(orderId: string, requestedBy: string): Promise<Order>;
}

export class FakeOpsData implements OpsData {
  orders: Order[] = [
    { id: "o-1", customerName: "Ada", status: "paid", totalCents: 12_000 },
    { id: "o-2", customerName: "Grace", status: "pending", totalCents: 4_500 },
    { id: "o-3", customerName: "Linus", status: "shipped", totalCents: 9_900 },
  ];
  docs: DocSnippet[] = [
    { id: "d-1", title: "Refund policy", text: "Refunds are allowed within 30 days." },
    { id: "d-2", title: "Shipping times", text: "Standard shipping takes 3-5 business days." },
  ];
  /** Every side effect that really ran. Assert on this to prove nothing ran without approval. */
  sentEmails: SentEmail[] = [];
  cancelled: string[] = [];

  async listOrders(filter: { status?: Order["status"]; limit: number }): Promise<Order[]> {
    return this.orders
      .filter((o) => filter.status === undefined || o.status === filter.status)
      .slice(0, filter.limit);
  }

  async searchDocs(query: string, limit: number): Promise<DocSnippet[]> {
    const q = query.toLowerCase();
    return this.docs
      .filter((d) => `${d.title} ${d.text}`.toLowerCase().includes(q))
      .slice(0, limit);
  }

  async sendEmail(email: SentEmail): Promise<{ messageId: string }> {
    this.sentEmails.push(email);
    return { messageId: `m-${this.sentEmails.length}` };
  }

  async cancelOrder(orderId: string, requestedBy: string): Promise<Order> {
    const order = this.orders.find((o) => o.id === orderId);
    if (!order) throw new Error(`unknown order ${orderId}`);
    order.status = "cancelled";
    this.cancelled.push(`${orderId}:${requestedBy}`);
    return order;
  }
}
