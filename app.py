import streamlit as st
import random

st.set_page_config(page_title="문해력 향상 챌린지", page_icon="📚")

st.title("📚 문해력 향상 챌린지")
st.write("글을 읽고 문제를 풀어보세요!")

# ------------------------------
# 지문 데이터
# ------------------------------

passages = [
    {
        "text": "여우는 숲 속에서 음식을 찾다가 우물에 비친 자신의 모습을 보고 다른 여우가 있다고 착각했다.",
        "question": "여우는 왜 우물 속을 들여다보았을까요?",
        "options": ["목이 말라서", "다른 여우가 있는 줄 알고", "물고기를 잡으려고", "놀기 위해"],
        "answer": 1
    },
    {
        "text": "민수는 비가 오는 날에도 우산을 쓰지 않고 학교에 갔다. 그는 빗속을 걷는 것이 좋았기 때문이다.",
        "question": "민수가 우산을 쓰지 않은 이유는 무엇인가요?",
        "options": ["우산이 없어서", "비를 좋아해서", "깜빡해서", "친구가 가져가서"],
        "answer": 1
    }
]

# ------------------------------
# 세션 상태 초기화
# ------------------------------

if "score" not in st.session_state:
    st.session_state.score = 0

if "question_index" not in st.session_state:
    st.session_state.question_index = random.randint(0, len(passages)-1)

data = passages[st.session_state.question_index]

# ------------------------------
# 지문 출력
# ------------------------------

st.subheader("📖 지문")
st.write(data["text"])

st.subheader("❓ 문제")

user_answer = st.radio(
    data["question"],
    data["options"]
)

if st.button("정답 확인"):
    if data["options"].index(user_answer) == data["answer"]:
        st.success("정답입니다! 👍")
        st.session_state.score += 1
    else:
        st.error("틀렸습니다. 다시 읽어보세요.")

st.write("현재 점수:", st.session_state.score)

if st.button("다음 문제"):
    st.session_state.question_index = random.randint(0, len(passages)-1)
    st.rerun()
