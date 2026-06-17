# 🎯 대학생 진로 추천 앱

MBTI 성격 유형 기반 진로 추천 웹 애플리케이션

## 기술 스택

- **Frontend**: Streamlit
- **Backend**: FastAPI
- **Container**: Docker / Docker Compose
- **Deploy**: AWS EC2

## 실행 방법

```bash
docker compose up --build -d
```

- Streamlit: http://localhost:8501
- FastAPI docs: http://localhost:8000/docs

## 프로젝트 구조

```
.
├── front/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── back/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```
