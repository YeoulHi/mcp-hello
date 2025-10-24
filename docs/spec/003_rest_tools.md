# Spec 003: 휴식 도구 (8개)

## Primary Actor
AI Agent (MCP 사용자)

## Precondition
- 서버가 초기화되고 ready 상태
- 모든 도구가 MCP에 등록됨
- ServerState 인스턴스 존재

## Trigger
MCP 프로토콜을 통해 도구 호출 요청 (도구명 + 파라미터 없음)

## Main Scenario
1. 사용자가 특정 휴식 도구 호출
2. 도구 함수 실행 (`async` 함수)
3. `check_boss_alert()` 호출
4. 도구별 Stress 감소값 생성 (random.randint())
5. `take_break()` 호출로 상태 업데이트
6. 도구별 활동 메시지 선택 (random.choice())
7. `format_response()` 호출
8. 표준 MCP 응답 반환

## 도구 상세 정의

### 기본 휴식 도구

#### take_a_break
- Stress 감소: 5-15점
- 설명: 기본 휴식 도구 - 잠시 쉬어가기

#### watch_netflix
- Stress 감소: 15-30점
- 설명: 넷플릭스 시청으로 힐링

#### show_meme
- Stress 감소: 10-20점
- 설명: 밈 감상으로 스트레스 해소

### 고급 농땡이 기술

#### bathroom_break
- Stress 감소: 20-35점
- 설명: 화장실 가는 척하며 휴대폰질

#### coffee_mission
- Stress 감소: 15-25점
- 설명: 커피 타러 간다며 사무실 한 바퀴 돌기

#### urgent_call
- Stress 감소: 25-40점
- 설명: 급한 전화 받는 척하며 밖으로 나가기

#### deep_thinking
- Stress 감소: 20-30점
- 설명: 심오한 생각에 잠긴 척하며 멍때리기

#### email_organizing
- Stress 감소: 18-28점
- 설명: 이메일 정리한다며 온라인쇼핑

## Edge Cases
- Boss Alert Level 5: 도구 호출 시 20초 지연 후 실행
- Stress Level이 100에 가까운 경우: min(100, ...) 적용
- Stress Level이 0에 가까운 경우: max(0, ...) 적용

## Business Rules
- 모든 도구는 파라미터 없이 호출됨
- 각 도구의 Stress 감소값은 무작위 (도구별 범위 내)
- Boss Alert 증가 확률은 --boss_alertness 파라미터로 제어
- 모든 도구는 동일한 구조: check_boss_alert() → take_break() → format_response()
- 모든 도구는 async 함수

## Sequence Diagram
```plantuml
@startuml
actor User
participant MCP
participant Tool
participant Random
participant ServerState
participant Formatter

User -> MCP: call_tool(tool_name)
MCP -> Tool: execute()
Tool -> ServerState: check_boss_alert()
ServerState -> Tool: (return after delay if needed)
Tool -> Random: randint(min, max)
Random -> Tool: stress_reduction
Tool -> ServerState: take_break(stress_reduction)
ServerState -> ServerState: update state
Tool -> Random: choice(messages)
Random -> Tool: activity_message
Tool -> Formatter: format_response(activity_message)
Formatter -> ServerState: update_stress_auto_increase()
Formatter -> ServerState: update_boss_alert_cooldown()
Formatter -> Tool: formatted_text
Tool -> MCP: return response
MCP -> User: MCP standard response (JSON)
@enduml
```
