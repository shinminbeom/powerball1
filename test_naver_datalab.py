import requests
import json

# 네이버 데이터랩 검색어 트렌드 API 테스트
url = "https://openapi.naver.com/v1/datalab/search"

headers = {
    "X-Naver-Client-Id": "8wup95D6igIACna6cpP5",
    "X-Naver-Client-Secret": "gOEkq2EAgn",
    "Content-Type": "application/json"
}

# 테스트 데이터: KBO와 EPL 검색 트렌드 비교
data = {
    "startDate": "2024-01-01",
    "endDate": "2024-10-31",
    "timeUnit": "month",
    "keywordGroups": [
        {
            "groupName": "KBO",
            "keywords": ["KBO 예측"]
        },
        {
            "groupName": "EPL",
            "keywords": ["EPL 예측"]
        }
    ]
}

print("=" * 60)
print("네이버 데이터랩 API 테스트")
print("=" * 60)
print(f"\n요청 URL: {url}")
print(f"\n요청 데이터:")
print(json.dumps(data, indent=2, ensure_ascii=False))

try:
    response = requests.post(url, json=data, headers=headers)

    print(f"\n응답 상태 코드: {response.status_code}")

    if response.status_code == 200:
        print("\n✅ API 호출 성공!")
        print("\n응답 데이터:")
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    else:
        print(f"\n❌ API 호출 실패")
        print(f"응답 내용: {response.text}")

except Exception as e:
    print(f"\n❌ 오류 발생: {str(e)}")

print("\n" + "=" * 60)
