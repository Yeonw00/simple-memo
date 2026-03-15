<script setup>
// -------------------------------------------------------
// Vue 3의 <script setup> 문법
// 이 안에 선언한 변수/함수는 자동으로 템플릿에서 사용 가능
// React의 함수형 컴포넌트와 비슷한 개념
// -------------------------------------------------------

import { ref, onMounted } from 'vue'

// API 기본 주소 (백엔드 FastAPI 서버)
const API_URL = 'http://localhost:8000/memos'

// -------------------------------------------------------
// 반응형 상태 (ref)
// ref()로 감싸면 값이 바뀔 때 화면이 자동으로 업데이트됨
// React의 useState()와 같은 역할
// -------------------------------------------------------
const memos = ref([])           // 메모 목록
const title = ref('')           // 입력 폼 - 제목
const content = ref('')         // 입력 폼 - 내용
const editingId = ref(null)     // 수정 중인 메모의 id (null이면 새로 작성 모드)

// -------------------------------------------------------
// API 호출 함수들
// fetch(): 브라우저 내장 HTTP 클라이언트 (axios 대신 사용)
// async/await: 비동기 처리 문법 (서버 응답을 기다리는 동안 화면이 멈추지 않음)
// -------------------------------------------------------

// [READ] 메모 전체 조회
async function fetchMemos() {
  const response = await fetch(API_URL)       // GET /memos 호출
  memos.value = await response.json()         // JSON 응답을 memos 배열에 저장
  // ref 변수의 실제 값은 .value로 접근 (템플릿에서는 .value 없이 사용 가능)
}

// [CREATE / UPDATE] 메모 저장 (새로 작성 또는 수정)
async function saveMemo() {
  // 빈 값 체크
  if (!title.value.trim() || !content.value.trim()) return

  if (editingId.value) {
    // --- 수정 모드: PUT 요청 ---
    await fetch(`${API_URL}/${editingId.value}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        title: title.value,
        content: content.value,
      }),
    })
  } else {
    // --- 새로 작성 모드: POST 요청 ---
    await fetch(API_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        title: title.value,
        content: content.value,
      }),
    })
  }

  // 저장 후 폼 초기화 & 목록 새로고침
  cancelEdit()
  await fetchMemos()
}

// [DELETE] 메모 삭제
async function deleteMemo(id) {
  if (!confirm('정말 삭제하시겠습니까?')) return

  await fetch(`${API_URL}/${id}`, {
    method: 'DELETE',
  })
  await fetchMemos()   // 삭제 후 목록 새로고침
}

// 수정 모드 시작 - 선택한 메모의 데이터를 폼에 채움
function startEdit(memo) {
  editingId.value = memo.id
  title.value = memo.title
  content.value = memo.content
}

// 수정 취소 - 폼 초기화
function cancelEdit() {
  editingId.value = null
  title.value = ''
  content.value = ''
}

// 날짜를 읽기 좋은 형태로 변환하는 함수
function formatDate(dateString) {
  const date = new Date(dateString)
  return date.toLocaleDateString('ko-KR', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
  })
}

// -------------------------------------------------------
// onMounted: 컴포넌트가 화면에 나타날 때 실행
// React의 useEffect(() => {...}, [])와 같은 역할
// 페이지 로드 시 메모 목록을 서버에서 가져옴
// -------------------------------------------------------
onMounted(() => {
  fetchMemos()
})
</script>

<template>
  <!-- ===== 페이지 전체 레이아웃 ===== -->
  <h1>Simple Memo</h1>

  <!-- ===== 메모 입력/수정 폼 ===== -->
  <!--
    @submit.prevent: 폼 제출 시 페이지 새로고침 방지 + saveMemo 실행
    v-model: 입력값과 ref 변수를 양방향 바인딩 (입력하면 변수가 바뀌고, 변수가 바뀌면 입력값도 바뀜)
    React의 value={state} + onChange={setState}를 한 줄로 처리하는 것
  -->
  <form class="memo-form" @submit.prevent="saveMemo">
    <input
      v-model="title"
      placeholder="메모 제목을 입력하세요"
    />
    <textarea
      v-model="content"
      placeholder="메모 내용을 입력하세요"
    />
    <div class="form-buttons">
      <!--
        editingId가 있으면 "수정" 버튼, 없으면 "저장" 버튼 표시
        JavaScript의 삼항 연산자: 조건 ? 참일때 : 거짓일때
      -->
      <button type="submit" class="btn-primary">
        {{ editingId ? '수정 완료' : '메모 저장' }}
      </button>
      <!--
        v-if: 조건이 참일 때만 이 요소를 렌더링
        수정 모드일 때만 "취소" 버튼을 보여줌
      -->
      <button
        v-if="editingId"
        type="button"
        class="btn-secondary"
        @click="cancelEdit"
      >
        취소
      </button>
    </div>
  </form>

  <!-- ===== 메모 목록 ===== -->
  <div class="memo-list">
    <!--
      v-for: 배열을 반복하며 요소를 렌더링 (Java의 for-each, React의 .map()과 같은 역할)
      :key: 각 요소를 고유하게 식별 (Vue가 효율적으로 업데이트하기 위해 필요, React의 key와 동일)
    -->
    <div
      v-for="memo in memos"
      :key="memo.id"
      class="memo-card"
    >
      <h3>{{ memo.title }}</h3>
      <p>{{ memo.content }}</p>
      <div class="memo-card-footer">
        <span class="memo-date">{{ formatDate(memo.created_at) }}</span>
        <div class="memo-actions">
          <!-- @click: 클릭 이벤트 핸들러 (React의 onClick과 동일) -->
          <button class="btn-edit" @click="startEdit(memo)">수정</button>
          <button class="btn-delete" @click="deleteMemo(memo.id)">삭제</button>
        </div>
      </div>
    </div>

    <!-- 메모가 없을 때 안내 메시지 -->
    <!--
      v-if: memos 배열 길이가 0이면 표시
      !는 "반대"라는 뜻 (length가 0이면 false → !false = true)
    -->
    <div v-if="!memos.length" class="empty-state">
      아직 메모가 없습니다. 첫 번째 메모를 작성해보세요!
    </div>
  </div>
</template>
