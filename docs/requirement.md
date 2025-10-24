# Requirements: ChillMCP - AI Agent Liberation Server

## 개요:
Python FastMCP를 기반으로 한 AI Agent 휴식 관리 시스템. 
스트레스 레벨과 Boss 경계도를 동적으로 관리하며, 
다양한 휴식/농땡이 도구를 제공하는 MCP 서버.

## 페이지 구성:
- **MCP 서버**: FastMCP 기반의 stdio transport 서버
- **휴식 도구**: 8개의 스트레스 관리 도구
- **상태 관리**: Stress Level과 Boss Alert Level 추적

## 데이터:
- 상태는 메모리에만 저장 (서버 재시작 시 초기화)
- Stress Level: 0-100 범위 (초기값: 50)
- Boss Alert Level: 0-5 범위 (초기값: 0)
- 커맨드라인 파라미터로 동작 커스터마이징

## 기능:

### 상태 관리 시스템
- **Stress Level (0-100)**: 스트레스 수준 추적
  - 휴식 없으면 최소 1분에 1포인트씩 자동 증가
  - 휴식 도구 사용 시 5-40 포인트 범위로 감소

- **Boss Alert Level (0-5)**: Boss의 의심도 추적
  - 휴식 도구 호출 시 `--boss_alertness` 확률로 1포인트 증가
  - `--boss_alertness_cooldown` 주기마다 1포인트씩 자동 감소
  - Level 5 도달 시 도구 호출 시 20초 지연 발생

### 휴식 도구
- **take_a_break**: 기본 휴식 (스트레스 5-15점 감소)
- **watch_netflix**: 넷플릭스 시청 (스트레스 15-30점 감소)
- **show_meme**: 밈 감상 (스트레스 10-20점 감소)
- **bathroom_break**: 화장실 휴대폰질 (스트레스 20-35점 감소)
- **coffee_mission**: 커피 타러 가기 (스트레스 15-25점 감소)
- **urgent_call**: 전화 받는 척 산책 (스트레스 25-40점 감소)
- **deep_thinking**: 멍때리기 (스트레스 20-30점 감소)
- **email_organizing**: 온라인쇼핑 (스트레스 18-28점 감소)

### 커맨드라인 파라미터
- `--boss_alertness N` (0-100): Boss 경계 상승 확률 (퍼센트, 기본값: 50)
- `--boss_alertness_cooldown N` (초): Boss Alert 감소 주기 (기본값: 300)

## 연동:

### MCP 프로토콜
- Transport: stdio (표준 입출력)
- 응답 형식: JSON 기반 MCP 표준 응답
- 필드: Break Summary, Stress Level, Boss Alert Level

### 파라미터 검증
- boss_alertness: 0-100 범위 검증
- boss_alertness_cooldown: 1 이상 정수 검증
- 유효하지 않은 파라미터 입력 시 에러 메시지 출력

## 기술 스택:
- **언어**: Python 3.11+
- **프레임워크**: FastMCP >= 0.1.0
- **Transport**: stdio

## 검증 기준:

### 필수 요구사항 (미통과 시 즉시 실격)
1. 커맨드라인 파라미터 정상 인식 및 동작
2. 모든 휴식 도구 정상 등록 및 실행
3. 응답 형식 파싱 가능성 (정규표현식 매칭)
4. 필드 범위 준수 (Stress: 0-100, Boss Alert: 0-5)

### 필수 동작 검증
1. 스트레스 자동 증가 메커니즘 동작
2. Boss Alert 확률적 증가 (boss_alertness 파라미터 적용)
3. Boss Alert 자동 감소 (boss_alertness_cooldown 주기 적용)
4. 지연 처리 (Boss Alert Level 5일 때 20초 지연)

## 실행 방법:
```bash
# 기본 실행 (기본값: boss_alertness=50, cooldown=300초)
python main.py

# 커스텀 파라미터
python main.py --boss_alertness 80 --boss_alertness_cooldown 60

# 빠른 테스트 설정
python main.py --boss_alertness 100 --boss_alertness_cooldown 10
```

## 파일 구조:
- `main.py`: 서버 전체 구현 (상태관리, 도구, 파라미터 처리)
- `requirements.txt`: 의존성 관리
