import streamlit as st
import requests
import os

BACKEND_URL = os.environ.get("BACKEND_URL", "http://backend:8000")

# ── 페이지 설정 ──────────────────────────────────────────────
st.set_page_config(
    page_title="대학생 진로 추천",
    page_icon="🎯",
    layout="centered",
)

# ── 스타일 ────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 800;
        text-align: center;
        color: #4F46E5;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        text-align: center;
        color: #6B7280;
        font-size: 1rem;
        margin-bottom: 2rem;
    }
    .result-box {
        background-color: #F0F4FF;
        border-left: 5px solid #4F46E5;
        border-radius: 8px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 1rem;
    }
    .career-badge {
        display: inline-block;
        background-color: #4F46E5;
        color: white;
        border-radius: 20px;
        padding: 0.3rem 0.9rem;
        margin: 0.25rem;
        font-size: 0.9rem;
    }
    .strength-badge {
        display: inline-block;
        background-color: #10B981;
        color: white;
        border-radius: 20px;
        padding: 0.3rem 0.9rem;
        margin: 0.25rem;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# ── 헤더 ────────────────────────────────────────────────────
st.markdown('<div class="main-title">🎯 대학생 진로 추천</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">MBTI 성격 유형을 선택하면 나에게 맞는 진로를 추천해드립니다</div>', unsafe_allow_html=True)

st.divider()

# ── MBTI 입력 ────────────────────────────────────────────────
st.subheader("📋 나의 MBTI를 선택해주세요")

col1, col2 = st.columns(2)
col3, col4 = st.columns(2)

with col1:
    ei = st.radio(
        "🔋 에너지 방향",
        options=["E (외향형)", "I (내향형)"],
        help="E: 외부 활동과 사람과의 교류에서 에너지를 얻음\nI: 혼자만의 시간과 내면 성찰에서 에너지를 얻음"
    )

with col2:
    ns = st.radio(
        "👁️ 인식 방식",
        options=["N (직관형)", "S (감각형)"],
        help="N: 미래의 가능성과 아이디어에 집중\nS: 현재의 사실과 구체적인 정보에 집중"
    )

with col3:
    tf = st.radio(
        "⚖️ 판단 방식",
        options=["T (사고형)", "F (감정형)"],
        help="T: 논리와 객관적 분석을 기반으로 결정\nF: 감정과 가치관을 기반으로 결정"
    )

with col4:
    jp = st.radio(
        "🗂️ 생활 방식",
        options=["J (판단형)", "P (인식형)"],
        help="J: 계획적이고 체계적으로 생활\nP: 유연하고 즉흥적으로 생활"
    )

# 선택값에서 첫 글자만 추출
ei_val = ei[0]
ns_val = ns[0]
tf_val = tf[0]
jp_val = jp[0]

mbti_preview = f"{ei_val}{ns_val}{tf_val}{jp_val}"

st.markdown(f"### 선택된 MBTI: **:violet[{mbti_preview}]**")

st.divider()

# ── 추천 버튼 ────────────────────────────────────────────────
if st.button("🚀 진로 추천 받기", use_container_width=True, type="primary"):
    with st.spinner("진로를 분석 중입니다..."):
        try:
            response = requests.post(
                f"{BACKEND_URL}/recommend",
                json={
                    "ei": ei_val,
                    "ns": ns_val,
                    "tf": tf_val,
                    "jp": jp_val,
                },
                timeout=10,
            )
            result = response.json()

            if "error" in result:
                st.error(result["error"])
            else:
                st.success(f"✅ **{result['mbti']}** 유형 분석 완료!")

                # 설명
                st.markdown(f"""
                <div class="result-box">
                    <b>📌 유형 설명</b><br>{result['description']}
                </div>
                """, unsafe_allow_html=True)

                # 추천 직업
                st.markdown("#### 💼 추천 직업")
                careers_html = "".join(
                    [f'<span class="career-badge">{c}</span>' for c in result["careers"]]
                )
                st.markdown(careers_html, unsafe_allow_html=True)

                st.markdown("")

                # 강점
                st.markdown("#### 💪 나의 강점")
                strengths_html = "".join(
                    [f'<span class="strength-badge">{s}</span>' for s in result["strengths"]]
                )
                st.markdown(strengths_html, unsafe_allow_html=True)

                st.markdown("")

                # 일하는 방식
                st.markdown(f"""
                <div class="result-box">
                    <b>🏢 나에게 맞는 업무 환경</b><br>{result['work_style']}
                </div>
                """, unsafe_allow_html=True)

        except requests.exceptions.ConnectionError:
            st.error("❌ 백엔드 서버에 연결할 수 없습니다. 서버 상태를 확인해주세요.")
        except Exception as e:
            st.error(f"❌ 오류가 발생했습니다: {e}")

# ── 푸터 ────────────────────────────────────────────────────
st.divider()
st.caption("ℹ️ 이 추천은 MBTI 성격 유형을 기반으로 하며 참고용입니다. 자신의 관심사와 역량을 함께 고려해보세요.")
