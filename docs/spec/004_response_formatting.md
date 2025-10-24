# Spec 004: 응답 포맷팅

## Primary Actor
도구 실행 함수

## Precondition
- 도구가 실행되고 상태 업데이트 완료
- Break Summary 문자열 생성됨
- ServerState 인스턴스에 현재 상태 값 존재

## Trigger
도구 함수가 `format_response()` 함수 호출

## Main Scenario
1. `format_response(break_summary)` 함수 호출
2. `update_stress_auto_increase()` 실행
   - 경과 시간에 따른 Stress Level 자동 증가
3. `update_boss_alert_cooldown()` 실행
   - Cooldown 주기에 따른 Boss Alert Level 자동 감소
4. 응답 문자열 생성
   - Break Summary (도구별 활동 설명)
   - 공백 라인 삽입
   - 파싱 가능한 필드들 추가
5. 포맷된 문자열 반환

## 응답 형식 정의
```
[Break Summary 활동 설명]

Break Summary: [활동 요약]
Stress Level: [0-100 정수]
Boss Alert Level: [0-5 정수]
```

## 예시 응답
```
화장실 타임! 휴대폰으로 힐링 중... 📱

Break Summary: 화장실 타임! 휴대폰으로 힐링 중... 📱
Stress Level: 25
Boss Alert Level: 2
```

## Edge Cases
- Stress Level 범위 초과: max(0, min(100, value)) 적용
- Boss Alert Level 범위 초과: max(0, min(5, value)) 적용
- Break Summary에 개행 문자: 그대로 포함
- Break Summary가 비어있음: 기본 메시지 사용

## Business Rules
- Break Summary는 도구별로 무작위 선택된 메시지
- Stress Level은 0-100 사이의 정수
- Boss Alert Level은 0-5 사이의 정수
- 필드 순서는 고정: Break Summary → Stress Level → Boss Alert Level
- 정규표현식 파싱 가능성 필수

## 정규표현식 패턴 (검증용)
```
Break Summary: (?P<summary>.+?)(?:\n|$)
Stress Level: (?P<stress>\d{1,3})
Boss Alert Level: (?P<boss_alert>[0-5])
```

## Sequence Diagram
```plantuml
@startuml
participant Tool
participant Formatter
participant ServerState
participant ResponseBuilder

Tool -> Formatter: format_response(break_summary)
Formatter -> ServerState: update_stress_auto_increase()
ServerState -> ServerState: calculate elapsed_minutes
ServerState -> ServerState: apply stress increase
Formatter -> ServerState: update_boss_alert_cooldown()
ServerState -> ServerState: calculate elapsed_seconds
ServerState -> ServerState: apply alert decrease
Formatter -> ResponseBuilder: append(break_summary)
ResponseBuilder -> ResponseBuilder: append empty line
Formatter -> ResponseBuilder: append("Break Summary: " + summary)
Formatter -> ServerState: get stress_level
ServerState -> ResponseBuilder: append("Stress Level: " + level)
Formatter -> ServerState: get boss_alert_level
ServerState -> ResponseBuilder: append("Boss Alert Level: " + level)
ResponseBuilder -> Formatter: complete response string
Formatter -> Tool: return formatted text
@enduml
```
