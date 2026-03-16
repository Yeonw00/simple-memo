# SQLAlchemy 2.0 스타일 import
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timezone

# database.py에서 만든 Base 클래스를 가져옴
from app.database import Base


# 메모 테이블 정의 - Java의 @Entity 클래스와 동일한 역할
class Memo(Base):
    # 실제 DB에 만들어질 테이블 이름
    __tablename__ = "memos"

    # Mapped[타입]: 이 컬럼이 파이썬에서 어떤 타입인지 명시
    # mapped_column(): Column()의 2.0 버전 (타입 체커가 이해할 수 있음)
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    content: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        default=lambda: datetime.now(timezone.utc),
    )
    updated_at: Mapped[datetime] = mapped_column(
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
