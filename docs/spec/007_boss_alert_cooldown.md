# Spec 007: Boss Alert Level 자동 감소 (Cooldown)

## Primary Actor
응답 포맷터 (format_response 함수)

## Precondition
- ServerState 인스턴스가 존재
- boss_alertness_cooldown 파라미터가 설정되어 있음 (초 단위)
- last_boss_cooldown_time이 초기화되어 있음
- 현재 Boss Alert Level이 0-5 범위 내

## Trigger
도구 호출 후 응답 포맷팅 단계에서 `update_boss_alert_cooldown()` 함수 호출

## Main Scenario
1. `update_boss_alert_cooldown()` 함수 호출
2. 현재 시간과 마지막 cooldown 시간 비교
3. 경과 시간을 초 단위로 계산
4. 경과 시간이 cooldown 주기 이상이면
   - 감소 횟수 계산 (int(elapsed_seconds / cooldown))
   - 그 횟수만큼 Boss Alert Level 감소
   - last_boss_cooldown_time을 현재 시간으로 업데이트
5. 감소된 Boss Alert Level을 0으로 제한 (max(0, ...))

## 계산 공식
```
elapsed_seconds = current_time - last_boss_cooldown_time
if elapsed_seconds >= boss_alertness_cooldown:
    decreases = int(elapsed_seconds / boss_alertness_cooldown)
    boss_alert_level = max(0, boss_alert_level - decreases)
    last_boss_cooldown_time = current_time
```

## 예시
- cooldown = 300초 (5분)
- 마지막 감소: 10:00:00
- 현재 시간: 10:15:45 (945초 경과)
- decreases = int(945 / 300) = int(3.15) = 3
- 새 Boss Alert Level = 이전값 - 3 (최소 0)

## 파라미터 커스터마이징
- `--boss_alertness_cooldown 300` (기본값, 5분)
- `--boss_alertness_cooldown 60` (1분, 빠른 감소)
- `--boss_alertness_cooldown 10` (10초, 테스트용 빠른 감소)

## Edge Cases
- 경과 시간이 cooldown 미만: 아무 변화 없음
- 경과 시간이 정확히 cooldown: 1포인트 감소
- 경과 시간이 cooldown의 배수 이상: 여러 번 감소
  - 예: 경과 600초, cooldown 300초 → 2포인트 감소
- Boss Alert Level이 이미 0: 변화 없음

## Business Rules
- 감소 단위: 1분(60초) 또는 설정된 cooldown 주기
- 감소값은 정수만 적용 (소수점 버림)
- 최소값 제한: 0
- cooldown은 1초 이상의 정수만 허용
- 도구 호출할 때마다 자동 감소 메커니즘 체크

## Sequence Diagram
```plantuml
@startuml
participant Tool
participant Formatter
participant ServerState
participant Timer

Tool -> Formatter: format_response()
Formatter -> ServerState: update_boss_alert_cooldown()
ServerState -> Timer: get current_time
Timer -> ServerState: current_time
ServerState -> ServerState: elapsed = current - last_cooldown
alt elapsed >= cooldown
    ServerState -> ServerState: decreases = int(elapsed / cooldown)
    ServerState -> ServerState: boss_alert_level -= decreases
    alt boss_alert_level < 0
        ServerState -> ServerState: boss_alert_level = 0
    end
    ServerState -> ServerState: last_cooldown_time = current
    ServerState -> Formatter: state updated
else
    ServerState -> Formatter: no change
end
Formatter -> Tool: continue formatting
@enduml
```
