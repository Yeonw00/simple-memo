# SQLAlchemy: 파이썬에서 가장 많이 쓰이는 ORM (Java의 JPA/Hibernate 같은 역할)
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# SQLite 데이터베이스 파일 경로 설정
# SQLite는 파일 하나로 동작하는 가벼운 DB (별도 서버 설치 불필요)
DATABASE_URL = "sqlite:///./memos.db"

# 엔진 생성 - DB와의 연결을 관리하는 객체
# connect_args: SQLite는 단일 스레드 제한이 있어서 이 옵션이 필요
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# 세션 팩토리 - DB 작업(쿼리, 저장 등)을 할 때마다 세션을 만들어 사용
# Java의 EntityManager와 비슷한 역할
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# 모든 모델(테이블)의 부모 클래스
# Java의 @Entity 클래스들이 상속받는 베이스 클래스와 비슷
class Base(DeclarativeBase):
    pass


# FastAPI에서 DB 세션을 사용하기 위한 의존성 함수
# 요청이 올 때 세션을 열고, 처리 끝나면 자동으로 닫아줌
# Java Spring의 @Transactional과 비슷한 개념
def get_db():
    db = SessionLocal()
    try:
        yield db  # yield: 이 함수를 "제너레이터"로 만듦 (FastAPI가 알아서 관리)
    finally:
        db.close()  # 요청 끝나면 반드시 세션 닫기
