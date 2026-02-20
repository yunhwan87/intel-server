from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,           # 위에서 지정한 주소만 허용
    allow_credentials=True,
    allow_methods=["*"],             # 모든 HTTP 메서드(GET, POST 등) 허용
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message:여기는 home입니다."}

@app.get("/about")
def about():
    return {
        "name": "김철수",
        "phone": "010-123-4567",
        "address": "서울시 종로구"
    }   
    
quotes = [
    "성공은 준비된 자에게 찾아온다.",
    "노력은 배신하지 않는다.",
    "오늘 걷지 않으면 내일은 뛰어야 한다."
]

@app.get("/quote") # 요청 URL: /quote
async def get_quote():
    # random.choice()를 사용하여 무작위로 하나 선택
    selected_quote = random.choice(quotes)
    return {"quote": selected_quote} # 응답 형식 준수

# 고양이 사진
@app.get("/random_cat")
def get_random_cat():
    # 외부 API로부터 데이터 받아오기
    url = "https://api.thecatapi.com/v1/images/search?limit=6"
    response = httpx.get(url)
    cats = response.json()
    print(cats)
    
    # 받아온 데이터를 리턴하기
    return cats

# 축제데이터
@app.get("/festival")
def get_festivals():
    service_key = os.getenv("FESTIVAL_SERVICE_KEY")
    
    # 데이터를 받아오기 위한 url 및 파라미터
    url = 'http://api.data.go.kr/openapi/tn_pubr_public_cltur_fstvl_api'
    params ={'serviceKey' : service_key, 'pageNo' : '1', 'numOfRows' : '100', 'type' : 'xml', 'type' : 'json'}

    # 데이터 받아오기
    response = httpx.get(url, params=params)
    data = response.json()
    
    # 리턴
    return data["response"]["body"]["items"]