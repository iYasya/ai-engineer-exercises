"""`Broker` on AWS SQS and SNS through boto3 (LocalStack in development)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from event_ingestion.broker import Message, QueueStats, Topology

if TYPE_CHECKING:  # boto3-stubs is a dev dependency: type hints only, never imported at runtime
    from mypy_boto3_sns import SNSClient
    from mypy_boto3_sqs import SQSClient


def make_clients(endpoint_url: str | None = None) -> tuple[SQSClient, SNSClient]:
    """boto3 clients; `endpoint_url` points at LocalStack (`http://localhost:4566`, dummy
    credentials, one region). Reads the endpoint from `AWS_ENDPOINT_URL` when it is None."""
    raise NotImplementedError


class Boto3Broker:
    """boto3 is synchronous: run every call through `asyncio.to_thread` so one slow call does
    not block the heartbeats of other messages."""

    def __init__(self, sqs: SQSClient, sns: SNSClient) -> None:
        self.sqs = sqs
        self.sns = sns

    async def create_topology(self, topology: Topology) -> None:
        """DLQ first, then the queue with `RedrivePolicy`, `VisibilityTimeout`, FIFO attributes
        (`FifoQueue`, `ContentBasedDeduplication`); the queue policy that lets the topic send;
        the subscription with `RawMessageDelivery` and a `FilterPolicy` on `event_type`.
        Calling it twice changes nothing."""
        raise NotImplementedError

    async def publish(
        self,
        topic: str,
        body: str,
        attributes: dict[str, str],
        *,
        group_id: str | None = None,
        dedup_id: str | None = None,
    ) -> str:
        """`sns.publish` with `MessageAttributes` as `String` data type. Wrap botocore errors
        that are worth retrying in `BrokerUnavailable`."""
        raise NotImplementedError

    async def receive(
        self, queue: str, *, max_messages: int = 10, wait_seconds: int = 20
    ) -> list[Message]:
        """`receive_message` with `MessageAttributeNames=["All"]` and
        `MessageSystemAttributeNames=["ApproximateReceiveCount", "MessageGroupId",
        "SentTimestamp"]`; `SentTimestamp` (milliseconds) becomes `Message.sent_timestamp`
        in seconds."""
        raise NotImplementedError

    async def delete(self, queue: str, receipt_handle: str) -> None:
        raise NotImplementedError

    async def change_visibility(self, queue: str, receipt_handle: str, seconds: int) -> None:
        raise NotImplementedError

    async def queue_stats(self, queue: str) -> QueueStats:
        """`ApproximateNumberOfMessages` and `ApproximateNumberOfMessagesNotVisible` from
        `get_queue_attributes`. SQS has no age attribute here; age is measured at receive."""
        raise NotImplementedError

    async def redrive(self, dlq: str) -> int:
        """`start_message_move_task` from the DLQ ARN, then poll until it is done; return the
        number of moved messages."""
        raise NotImplementedError
