# 우리 반 출석체크 앱 (Streamlit)
import json
import os
from datetime import datetime, timedelta, timezone

import streamlit as st

STATES = ["출석", "지각", "결석"]
FILE = "attendance.json"


def load_records():
    """저장된 기록 불러오기: {날짜: [1번 상태, 2번 상태, ...]}"""
    if os.path.exists(FILE):
        with open(FILE, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_records(records):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False)


def count_states(result):
    counts = [0, 0, 0]
    for state in result:
        for k in range(len(STATES)):
            if state == STATES[k]:
                counts[k] += 1
    return counts


def make_csv(result):
    text = "번호,상태\n"
    for i in range(len(result)):
        text += f"{i + 1},{result[i]}\n"
    return text


st.title("우리 반 출석체크")

today = datetime.now(timezone(timedelta(hours=9))).date()   # 한국 시간
day = str(st.date_input("날짜", today))
size = st.number_input("반 인원수", min_value=1, max_value=50, value=30)

records = load_records()
saved = records.get(day, [])

result = []
for i in range(size):
    index = 0                       # 기본값은 출석
    if i < len(saved):
        index = STATES.index(saved[i])
    state = st.radio(f"{i + 1}번", STATES, index=index,
                     horizontal=True, key=f"{day}-{i}")
    result.append(state)

counts = count_states(result)
st.subheader(f"출석 {counts[0]} · 지각 {counts[1]} · 결석 {counts[2]}")

if st.button("출석 저장", type="primary"):
    records[day] = result
    save_records(records)
    st.success(day + " 출석을 저장했어요.")

st.download_button("결과 파일 받기", make_csv(result).encode("utf-8-sig"),
                   file_name=f"출석_{day}.csv", mime="text/csv")
