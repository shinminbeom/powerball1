import requests
import json

# 네이버 데이터랩 검색어 트렌드 API 테스트 (단순 키워드)
url = "https://openapi.naver.com/v1/datalab/search"

headers = {
    "X-Naver-Client-Id": "8wup95D6igIACna6cpP5",
    "X-Naver-Client-Secret": "gOEkq2EAgn",
    "Content-Type": "application/json"
}

# 더 간단한 테스트: 파워볼 단일 키워드
data = {
    "startDate": "2024-10-01",
    "endDate": "2024-10-31",
    "timeUnit": "date",
    "keywordGroups": [
        {
            "groupName": "파워볼",
            "keywords": ["파워볼"]
        }
    ]
}

print("=" * 60)
print("네이버 데이터랩 API 테스트 (단순 키워드)")
print("=" * 60)
print(f"\n요청 데이터:")
print(json.dumps(data, indent=2, ensure_ascii=False))

try:
    response = requests.post(url, json=data, headers=headers)

    print(f"\n응답 상태 코드: {response.status_code}")
    print(f"응답 헤더: {dict(response.headers)}")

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
