from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.database import engine, get_db, Base
from app.models import Memo
from app.schemas import MemoCreate, MemoUpdate, MemoResponse

# 앱 시작 시 테이블 자동 생성 (테이블이 이미 있으면 무시)
# Java의 spring.jpa.hibernate.ddl-auto=update 와 비슷
Base.metadata.create_all(bind=engine)

# FastAPI 앱 생성
app = FastAPI()

# CORS 설정 - Vue 개발서버(5173)에서 오는 요청 허용
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# 메모 CRUD API
# ============================================================


# [CREATE] 메모 생성 - POST /memos
# Depends(get_db): 요청마다 DB 세션을 자동으로 주입 (Spring의 @Autowired와 비슷)
@app.post("/memos", response_model=MemoResponse)
def create_memo(memo: MemoCreate, db: Session = Depends(get_db)):
    # MemoCreate 스키마 -> Memo 모델 객체로 변환
    # **memo.model_dump(): 딕셔너리를 풀어서 키워드 인자로 전달
    # 예: {"title": "제목", "content": "내용"} -> Memo(title="제목", content="내용")
    db_memo = Memo(**memo.model_dump())
    db.add(db_memo)       # INSERT 준비
    db.commit()           # 실제 DB에 저장
    db.refresh(db_memo)   # 저장 후 자동생성된 id, 날짜 등을 다시 읽어옴
    return db_memo


# [READ] 메모 전체 조회 - GET /memos
# list[MemoResponse]: 파이썬 타입힌트로 "MemoResponse의 리스트"를 의미
@app.get("/memos", response_model=list[MemoResponse])
def get_memos(db: Session = Depends(get_db)):
    return db.query(Memo).order_by(Memo.created_at.desc()).all()


# [READ] 메모 단건 조회 - GET /memos/{memo_id}
# {memo_id}: 경로 변수 (Spring의 @PathVariable과 동일)
@app.get("/memos/{memo_id}", response_model=MemoResponse)
def get_memo(memo_id: int, db: Session = Depends(get_db)):
    memo = db.query(Memo).filter(Memo.id == memo_id).first()
    if not memo:
        # HTTP 404 에러를 던짐 (Spring의 ResponseStatusException과 비슷)
        raise HTTPException(status_code=404, detail="메모를 찾을 수 없습니다")
    return memo


# [UPDATE] 메모 수정 - PUT /memos/{memo_id}
@app.put("/memos/{memo_id}", response_model=MemoResponse)
def update_memo(memo_id: int, memo_update: MemoUpdate, db: Session = Depends(get_db)):
    memo = db.query(Memo).filter(Memo.id == memo_id).first()
    if not memo:
        raise HTTPException(status_code=404, detail="메모를 찾을 수 없습니다")

    # 수정할 필드를 하나씩 업데이트
    memo.title = memo_update.title
    memo.content = memo_update.content

    db.commit()
    db.refresh(memo)
    return memo


# [DELETE] 메모 삭제 - DELETE /memos/{memo_id}
@app.delete("/memos/{memo_id}")
def delete_memo(memo_id: int, db: Session = Depends(get_db)):
    memo = db.query(Memo).filter(Memo.id == memo_id).first()
    if not memo:
        raise HTTPException(status_code=404, detail="메모를 찾을 수 없습니다")

    db.delete(memo)
    db.commit()
    return {"message": "메모가 삭제되었습니다"}
