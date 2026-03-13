# SQLAlchemy의 컬럼 타입들을 import
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone

# database.py에서 만든 Base 클래스를 가져옴
from app.database import Base


# 메모 테이블 정의 - Java의 @Entity 클래스와 동일한 역할
class Memo(Base):
    # 실제 DB에 만들어질 테이블 이름
    __tablename__ = "memos"

    # 컬럼 정의 (Java의 @Id, @Column 등과 비슷)
    id = Column(Integer, primary_key=True, index=True)  # 자동 증가 PK
    title = Column(String, nullable=False)               # 메모 제목 (필수)
    content = Column(String, nullable=False)              # 메모 내용 (필수)
    created_at = Column(                                  # 생성 시간 (자동 기록)
        DateTime,
        default=lambda: datetime.now(timezone.utc),
    )
    updated_at = Column(                                  # 수정 시간 (자동 갱신)
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
