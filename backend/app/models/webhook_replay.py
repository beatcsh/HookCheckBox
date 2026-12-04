import uuid
from datetime import datetime, timezone
from sqlalchemy import String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base

class WebhookReplay(Base):
    __tablename__ = "webhook_replays"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid = True),
        primary_key = True,
        default = uuid.uuid4
    )

    request_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid = True),
        ForeignKey("webhook_requests.id", ondelete = "CASCADE"),
        nullable = False
    )

    target_url: Mapped[str] = mapped_column(
        String(2048), nullable = False
    )

    status_code: Mapped[int | None] = mapped_column(
        nullable = True
    )

    response_body: Mapped[str | None] = mapped_column(
        Text,
        nullable = True
    )

    response_headers: Mapped[dict | None] = mapped_column(
        JSON,
        nullable = True
    )

    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable = True
    )

    executed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone = True),
        default = lambda: datetime.now(timezone.utc),
        nullable = False
    )