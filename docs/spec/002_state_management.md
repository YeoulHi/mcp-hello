# Spec 002: 상태 관리 시스템

## Primary Actor
MCP 서버 (내부 시스템)

## Precondition
- 서버가 초기화된 상태
- ServerState 전역 인스턴스 존재
- 초기 Stress Level = 50, Boss Alert Level = 0

## Trigger
- 휴식 도구 호출
- 타이머 경과 (자동 상태 업데이트)
- 포맷 응답 생성

## Main Scenario
1. 휴식 도구가 호출됨
2. `check_boss_alert()` 실행
   - Boss Alert Level이 5 이상이면 20초 대기
3. `take_break()` 실행
   - Stress Level 감소 (도구별로 5-40 포인트)
   - Boss Alert Level 증가 확률 적용 (boss_alertness 파라미터)
   - 마지막 활동 시간 업데이트
4. `update_stress_auto_increase()` 실행
   - 경과 시간 계산
   - 1분 이상 경과 시 경과 분만큼 Stress Level 증가
5. `update_boss_alert_cooldown()` 실행
   - 경과 시간 계산
   - cooldown 주기마다 Boss Alert Level 1점 감소
6. `format_response()` 반환
   - Break Summary + Stress/Boss Alert 정보 포함

## Edge Cases
- Stress Level 음수: max(0, ...) 로 0으로 고정
- Stress Level 100 초과: min(100, ...) 로 100으로 고정
- Boss Alert Level 음수: max(0, ...) 로 0으로 고정
- Boss Alert Level 5 초과: min(5, ...) 로 5로 고정
- 도구 호출 직후 자동 증가: 경과 시간이 0에 가깝다면 증가 없음

## Business Rules
- Stress Level 범위: 0-100 (초기값 50)
- Boss Alert Level 범위: 0-5 (초기값 0)
- 자동 증가: 최소 1분에 1포인트 (초 단위 계산)
- 자동 감소: boss_alertness_cooldown 주기마다 1포인트
- Boss Alert Level 5: 도구 호출 시 20초 지연

## Sequence Diagram
```plantuml
@startuml
actor MCP as MCP
participant Tool
participant ServerState
participant Formatter

MCP -> Tool: call_tool()
Tool -> ServerState: check_boss_alert()
alt boss_alert_level >= 5
    ServerState -> ServerState: sleep(20)
else
    ServerState -> ServerState: return immediately
end
Tool -> ServerState: take_break(stress_reduction)
ServerState -> ServerState: stress_level -= reduction
ServerState -> ServerState: boss_alert_level += random(boss_alertness%)
ServerState -> ServerState: update last_activity_time
Tool -> Formatter: format_response(break_summary)
Formatter -> ServerState: update_stress_auto_increase()
ServerState -> ServerState: elapsed_minutes calculate
alt elapsed >= 1
    ServerState -> ServerState: stress_level += minutes
else
    ServerState -> ServerState: no change
end
Formatter -> ServerState: update_boss_alert_cooldown()
ServerState -> ServerState: elapsed_seconds calculate
alt elapsed >= cooldown
    ServerState -> ServerState: boss_alert_level -= decreases
else
    ServerState -> ServerState: no change
end
Formatter -> Formatter: build response string
Formatter -> MCP: return formatted response
@enduml
```
