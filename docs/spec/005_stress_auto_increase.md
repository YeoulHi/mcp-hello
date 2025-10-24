# Spec 005: 스트레스 자동 증가

## Primary Actor
응답 포맷터 (format_response 함수)

## Precondition
- ServerState 인스턴스가 존재
- last_activity_time이 초기화되어 있음
- 현재 Stress Level이 0-100 범위 내

## Trigger
도구 호출 후 응답 포맷팅 단계에서 `update_stress_auto_increase()` 함수 호출

## Main Scenario
1. `update_stress_auto_increase()` 함수 호출
2. 현재 시간과 마지막 활동 시간 비교
3. 경과 시간을 분 단위로 계산 (소수점 포함)
4. 경과 시간이 1분 이상이면
   - 정수 부분만 추출 (int(elapsed_minutes))
   - 그 만큼 Stress Level 증가
   - last_activity_time을 현재 시간으로 업데이트
5. 증가된 Stress Level을 100으로 제한 (min(100, ...))

## 계산 공식
```
elapsed_minutes = (current_time - last_activity_time) / 60
if elapsed_minutes >= 1:
    increase = int(elapsed_minutes)
    stress_level = min(100, stress_level + increase)
    last_activity_time = current_time
```

## 예시
- 마지막 활동: 10:00:00
- 현재 시간: 10:05:30 (5분 30초 경과)
- elapsed_minutes = 330 / 60 = 5.5
- increase = int(5.5) = 5
- 새 Stress Level = 이전값 + 5 (최대 100)

## Edge Cases
- 경과 시간이 1분 미만: 아무 변화 없음
- 경과 시간이 정확히 1분: 1포인트 증가
- 경과 시간이 매우 큼 (예: 1시간): 60포인트 증가 후 100으로 제한
- Stress Level이 이미 100: 변화 없음

## Business Rules
- 최소 증가 단위: 1분 (1분 미만 경과 시 증가 없음)
- 증가값은 정수만 적용 (소수점 버림)
- 최대값 제한: 100
- 도구 호출할 때마다 last_activity_time 갱신
- 타이머처럼 독립적으로 동작하는 것이 아닌, 도구 호출 시점에만 계산

## Sequence Diagram
```plantuml
@startuml
participant Tool
participant Formatter
participant ServerState
participant Timer

Tool -> Formatter: format_response()
Formatter -> ServerState: update_stress_auto_increase()
ServerState -> Timer: get current_time
Timer -> ServerState: current_time
ServerState -> ServerState: elapsed = (current - last_activity) / 60
alt elapsed >= 1
    ServerState -> ServerState: increase = int(elapsed)
    ServerState -> ServerState: stress_level += increase
    alt stress_level > 100
        ServerState -> ServerState: stress_level = 100
    end
    ServerState -> ServerState: last_activity_time = current
    ServerState -> Formatter: state updated
else
    ServerState -> Formatter: no change
end
Formatter -> Tool: continue formatting
@enduml
```
