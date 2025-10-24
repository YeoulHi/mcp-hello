# Spec 008: Boss Alert Level 5 지연 처리

## Primary Actor
도구 실행 함수

## Precondition
- 서버가 초기화되고 실행 중
- ServerState 인스턴스가 존재
- Boss Alert Level이 설정되어 있음 (0-5)

## Trigger
도구 호출 후 `check_boss_alert()` 함수 호출 (도구 함수의 첫 번째 단계)

## Main Scenario
1. 도구 함수가 호출됨
2. `check_boss_alert()` 함수 실행 (async)
3. Boss Alert Level 확인
   - 5 이상이면 20초 대기 (asyncio.sleep(20))
   - 5 미만이면 즉시 반환
4. 대기 완료 후 도구 계속 실행
5. Stress 감소 및 Boss Alert 증가 로직 진행
6. 응답 포맷팅 및 반환

## 지연 조건
```
if boss_alert_level >= 5:
    await asyncio.sleep(20)
```

## 예시 시나리오
1. Boss Alert Level = 5
2. 사용자가 take_a_break 도구 호출
3. check_boss_alert() 실행
4. 20초 대기
5. 20초 후 나머지 로직 실행
6. 응답 반환

## 경우의 수
- Boss Alert Level = 0-4: 지연 없음 (즉시 반환)
- Boss Alert Level = 5: 20초 지연
- Boss Alert Level > 5: 불가능 (max(5, ...) 로 제한)

## Edge Cases
- 도구 호출 중 Boss Alert Level이 감소: 다음 도구부터 적용
- 여러 도구 연속 호출: 각 도구마다 독립적으로 체크
- 네트워크 지연 포함: 총 응답 시간 = 네트워크 지연 + 20초

## Business Rules
- 지연 시간: 정확히 20초 (변경 불가)
- 지연은 도구 실행 전에 적용
- 비동기 처리 (asyncio.sleep 사용)
- Boss Alert Level 5에서만 지연 발생
- 지연 중 다른 작업 가능 (비차단)

## Sequence Diagram
```plantuml
@startuml
actor User
participant Tool
participant ServerState
participant Async
participant Formatter

User -> Tool: call tool()
activate Tool
Tool -> ServerState: check_boss_alert()
activate ServerState
alt boss_alert_level >= 5
    ServerState -> Async: sleep(20 seconds)
    activate Async
    Async -> Async: waiting...
    Async -> ServerState: sleep completed
    deactivate Async
    ServerState -> Tool: return
else
    ServerState -> Tool: return immediately
end
deactivate ServerState
Tool -> Tool: apply stress reduction
Tool -> ServerState: take_break()
ServerState -> Tool: state updated
Tool -> Formatter: format_response()
Formatter -> Tool: formatted response
Tool -> User: return response (20+ seconds later)
deactivate Tool
@enduml
```
