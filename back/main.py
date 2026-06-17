from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="진로 추천 API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# MBTI별 추천 직업 데이터
MBTI_CAREERS = {
    "INTJ": {
        "description": "전략가형 — 독창적이고 분석적이며 계획적인 성격",
        "careers": ["데이터 과학자", "전략 컨설턴트", "소프트웨어 아키텍트", "연구원", "경영 분석가", "투자 분석가"],
        "strengths": ["장기적 사고", "독립적 문제 해결", "높은 집중력"],
        "work_style": "혼자 깊이 파고드는 환경, 명확한 목표와 자율성이 주어지는 직무에서 강점을 발휘합니다."
    },
    "INTP": {
        "description": "논리술사형 — 논리적이고 창의적이며 유연한 사상가",
        "careers": ["소프트웨어 개발자", "철학자/교수", "수학자", "시스템 분석가", "AI 연구원", "과학자"],
        "strengths": ["논리적 분석", "창의적 문제 해결", "이론적 사고"],
        "work_style": "복잡한 문제를 해결하고 새로운 아이디어를 탐구하는 연구·개발 환경이 잘 맞습니다."
    },
    "ENTJ": {
        "description": "통솔자형 — 대담하고 상상력이 풍부하며 의지가 강한 리더",
        "careers": ["CEO/경영자", "변호사", "경영 컨설턴트", "정치인", "금융 관리자", "프로젝트 매니저"],
        "strengths": ["리더십", "전략적 사고", "목표 지향"],
        "work_style": "팀을 이끌고 큰 그림을 그리는 리더십 포지션에서 최고의 역량을 발휘합니다."
    },
    "ENTP": {
        "description": "변론가형 — 영리하고 호기심이 많은 사색가",
        "careers": ["창업가/스타트업 창업자", "변호사", "광고 기획자", "UX 디자이너", "마케터", "저널리스트"],
        "strengths": ["창의적 발상", "설득력", "다양한 분야 적응"],
        "work_style": "아이디어를 자유롭게 펼칠 수 있고 다양한 사람과 토론하는 환경을 좋아합니다."
    },
    "INFJ": {
        "description": "옹호자형 — 조용하고 신비로우며 사람들에게 영감을 주는 이상주의자",
        "careers": ["심리상담사", "사회복지사", "작가", "HR 전문가", "교사", "비영리단체 활동가"],
        "strengths": ["공감 능력", "통찰력", "헌신적 태도"],
        "work_style": "사람의 성장을 돕고 의미 있는 변화를 만드는 일에서 깊은 보람을 느낍니다."
    },
    "INFP": {
        "description": "중재자형 — 시적이고 친절하며 이타적인 성격",
        "careers": ["작가/소설가", "그래픽 디자이너", "심리상담사", "사서", "예술가", "영상 제작자"],
        "strengths": ["창의성", "공감 능력", "가치 중심 사고"],
        "work_style": "자신의 가치관과 일치하는 창의적·인문적 분야에서 높은 몰입도를 보입니다."
    },
    "ENFJ": {
        "description": "선도자형 — 카리스마 넘치고 영감을 주는 리더",
        "careers": ["교사/교수", "HR 매니저", "이벤트 기획자", "커뮤니케이션 전문가", "코치", "사회복지사"],
        "strengths": ["소통 능력", "리더십", "타인 동기부여"],
        "work_style": "사람들과 적극적으로 소통하며 팀을 이끌고 성장시키는 환경이 최적입니다."
    },
    "ENFP": {
        "description": "활동가형 — 열정적이고 창의적인 사교적 자유인",
        "careers": ["마케터", "창업가", "배우/크리에이터", "홍보 전문가", "여행 작가", "교육 콘텐츠 크리에이터"],
        "strengths": ["열정", "사람 끌어모으는 능력", "다양한 아이디어"],
        "work_style": "자유롭고 다양한 환경에서 사람들과 함께 창의적인 일을 할 때 에너지가 넘칩니다."
    },
    "ISTJ": {
        "description": "현실주의자형 — 신뢰할 수 있고 실용적이며 사실에 집중하는 성격",
        "careers": ["회계사/세무사", "공무원", "법무사", "품질관리 전문가", "데이터베이스 관리자", "군인/경찰"],
        "strengths": ["책임감", "정확성", "체계적 업무 처리"],
        "work_style": "규칙과 절차가 명확하고 책임 범위가 분명한 안정적인 환경에서 강점을 발휘합니다."
    },
    "ISFJ": {
        "description": "수호자형 — 헌신적이고 따뜻한 수호자",
        "careers": ["간호사", "초등교사", "영양사", "사회복지사", "행정직", "고객 서비스 전문가"],
        "strengths": ["배려심", "꼼꼼함", "안정적 지원"],
        "work_style": "다른 사람을 돌보고 지원하는 역할에서 높은 만족감을 느끼며, 조용히 최선을 다합니다."
    },
    "ESTJ": {
        "description": "경영자형 — 질서와 규칙을 중시하는 탁월한 관리자",
        "careers": ["관리자/팀장", "공무원", "법률가", "재무 관리자", "군 장교", "운영 관리자"],
        "strengths": ["조직력", "결단력", "리더십"],
        "work_style": "명확한 목표와 구조 안에서 팀을 관리하고 성과를 내는 역할에 강점이 있습니다."
    },
    "ESFJ": {
        "description": "집정관형 — 배려심이 많고 사교적인 협력자",
        "careers": ["간호사", "교사", "이벤트 플래너", "영업 전문가", "고객 관리자", "HR 담당자"],
        "strengths": ["협력", "소통", "타인 배려"],
        "work_style": "사람들과 협력하며 조화로운 분위기를 만들어나가는 환경에서 빛을 발합니다."
    },
    "ISTP": {
        "description": "장인형 — 대담하고 실용적인 실험가",
        "careers": ["엔지니어", "파일럿", "외과의사", "경찰/소방관", "기계공", "IT 기술자"],
        "strengths": ["문제 해결", "손재주", "침착한 위기 대응"],
        "work_style": "실제로 손으로 만지고 분석하며 즉각적인 문제를 해결하는 실무 환경에서 탁월합니다."
    },
    "ISFP": {
        "description": "모험가형 — 유연하고 매력적인 예술가",
        "careers": ["패션 디자이너", "사진작가", "뮤지션", "요리사", "물리치료사", "인테리어 디자이너"],
        "strengths": ["감각적 표현", "개방성", "조화 추구"],
        "work_style": "자신만의 감각으로 아름다움과 조화를 표현할 수 있는 창의적 분야에 끌립니다."
    },
    "ESTP": {
        "description": "사업가형 — 스마트하고 에너지 넘치는 위험 감수자",
        "careers": ["기업가", "영업 전문가", "주식 트레이더", "스포츠 선수/코치", "마케터", "부동산 에이전트"],
        "strengths": ["실행력", "설득력", "순발력"],
        "work_style": "빠른 의사결정과 현장 대응이 필요한 다이나믹한 환경에서 최고의 성과를 냅니다."
    },
    "ESFP": {
        "description": "연예인형 — 자발적이고 활기차며 열정적인 엔터테이너",
        "careers": ["배우/방송인", "유튜버/크리에이터", "이벤트 MC", "여행 가이드", "유아교사", "뷰티 아티스트"],
        "strengths": ["에너지", "즉흥성", "사람 끌어들이는 능력"],
        "work_style": "사람들과 함께 어울리고 현장에서 즉각적으로 반응하는 활기찬 환경을 좋아합니다."
    },
}


class MBTIInput(BaseModel):
    ei: str  # E or I
    ns: str  # N or S
    tf: str  # T or F
    jp: str  # J or P


@app.get("/")
def root():
    return {"message": "진로 추천 API 서버가 정상 동작 중입니다."}


@app.post("/recommend")
def recommend_career(data: MBTIInput):
    mbti = (data.ei + data.ns + data.tf + data.jp).upper()

    if mbti not in MBTI_CAREERS:
        return {"error": f"'{mbti}'는 유효하지 않은 MBTI입니다."}

    info = MBTI_CAREERS[mbti]
    return {
        "mbti": mbti,
        "description": info["description"],
        "careers": info["careers"],
        "strengths": info["strengths"],
        "work_style": info["work_style"],
    }
