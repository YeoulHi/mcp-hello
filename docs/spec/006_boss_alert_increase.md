# Spec 006: Boss Alert Level 증가 (확률적)

## Primary Actor
상태 관리 시스템 (take_break 함수)

## Precondition
- ServerState 인스턴스가 존재
- boss_alertness 파라미터가 설정되어 있음 (0-100)
- 현재 Boss Alert Level이 0-5 범위 내

## Trigger
도구 호출 후 `take_break()` 함수 내에서 실행

## Main Scenario
1. `take_break()` 함수 호출
2. Stress Level 감소 적용
3. 확률 계산 로직 실행
   - random.randint(1, 100) 생성
   - boss_alertness 파라미터와 비교
   - 생성값 <= boss_alertness이면 증가
4. 조건 충족 시 Boss Alert Level 1 증가
5. 최대값 5로 제한 (min(5, ...))
6. last_activity_time 업데이트

## 확률 계산 공식
```
if random.randint(1, 100) <= boss_alertness:
    boss_alert_level = min(5, boss_alert_level + 1)
```

## 확률 해석
- `--boss_alertness 0`: 증가 확률 0% (항상 증가 안 함)
- `--boss_alertness 50`: 증가 확률 50%
- `--boss_alertness 100`: 증가 확률 100% (항상 증가)

## 예시
- `--boss_alertness 80` 설정
- 도구 호출 시 1-100 사이의 무작위 숫자 생성
- 생성된 숫자 <= 80이면 Boss Alert Level 1 증가
- 확률: 80/100 = 80%

## Edge Cases
- boss_alertness가 0: 증가 불가능
- boss_alertness가 100: 항상 증가
- Boss Alert Level이 이미 5: 변화 없음 (min(5, 6) = 5)
- 여러 도구 연속 호출: 각 호출마다 독립적으로 확률 계산

## Business Rules
- 매 도구 호출마다 새로운 난수 생성
- 난수 범위는 1-100 (inclusive)
- boss_alertness 파라미터는 0-100 정수만 허용
- 파라미터 미제공 시 기본값 50 사용
- Boss Alert Level 최대값: 5

## Sequence Diagram
```plantuml
@startuml
participant Tool
participant ServerState
participant Random
participant StateUpdater

Tool -> ServerState: take_break(stress_reduction)
ServerState -> ServerState: stress_level -= stress_reduction
ServerState -> Random: randint(1, 100)
Random -> ServerState: random_value
ServerState -> StateUpdater: check if random_value <= boss_alertness
alt random_value <= boss_alertness
    StateUpdater -> ServerState: increment boss_alert
    ServerState -> ServerState: boss_alert_level += 1
    alt boss_alert_level > 5
        ServerState -> ServerState: boss_alert_level = 5
    end
else
    ServerState -> StateUpdater: no increment
end
ServerState -> ServerState: last_activity_time = current_time
ServerState -> Tool: state updated
@enduml
```
