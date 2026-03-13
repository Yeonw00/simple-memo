# Pydantic: 데이터 검증 라이브러리
# Java의 DTO(Data Transfer Object) + Bean Validation(@NotNull 등)과 비슷한 역할
from pydantic import BaseModel
from datetime import datetime


# 메모 생성할 때 클라이언트가 보내는 데이터 형태
# title과 content만 있으면 됨 (id, 날짜는 서버에서 자동 생성)
class MemoCreate(BaseModel):
    title: str      # 파이썬 타입힌트 문법: 변수명: 타입
    content: str


# 메모 수정할 때 클라이언트가 보내는 데이터 형태
class MemoUpdate(BaseModel):
    title: str
    content: str


# API 응답으로 돌려줄 메모 데이터 형태 (모든 필드 포함)
class MemoResponse(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime
    updated_at: datetime

    # SQLAlchemy 모델 객체를 자동으로 Pydantic 모델로 변환할 수 있게 해주는 설정
    # 이게 없으면 ORM 객체를 JSON 응답으로 바꿀 수 없음
    model_config = {"from_attributes": True}
