# Spec 001: 서버 초기화 및 파라미터 처리

## Primary Actor
시스템 관리자 / 개발자 (사용자)

## Precondition
- Python 3.11 이상 설치됨
- FastMCP >= 0.1.0 설치됨
- main.py 파일 존재함

## Trigger
사용자가 `python main.py` 또는 커맨드라인 파라미터와 함께 서버를 실행

## Main Scenario
1. 사용자가 커맨드라인에서 `python main.py [옵션]` 실행
2. ArgumentParser가 커맨드라인 인자 파싱
3. 파라미터 유효성 검증
   - `--boss_alertness`: 0-100 범위 확인
   - `--boss_alertness_cooldown`: 1 이상 정수 확인
4. ServerState 전역 인스턴스 초기화
   - Stress Level: 50
   - Boss Alert Level: 0
   - boss_alertness, boss_alertness_cooldown 설정
5. FastMCP 서버 시작 (stdio transport)
6. 도구들 등록 및 ready 상태 진입

## Edge Cases
- 옵션 미제공: 기본값 사용 (boss_alertness=50, cooldown=300)
- boss_alertness 범위 초과: 에러 메시지 출력, 서버 시작 중단
- boss_alertness_cooldown < 1: 에러 메시지 출력, 서버 시작 중단
- 잘못된 형식의 파라미터: ArgumentParser 자동 에러 처리

## Business Rules
- `--boss_alertness`는 0-100 사이의 정수만 허용
- `--boss_alertness_cooldown`는 1 이상의 정수만 허용
- 파라미터 미제공 시 기본값으로 작동해야 함
- 파라미터 검증 실패 시 서버는 시작하지 않음

## Sequence Diagram
```plantuml
@startuml
actor User
participant CLI
participant ArgumentParser
participant ServerState
participant FastMCP

User -> CLI: python main.py --boss_alertness 80 --boss_alertness_cooldown 60
CLI -> ArgumentParser: parse_args()
ArgumentParser -> ArgumentParser: validate parameters
alt validation failed
    ArgumentParser -> User: error message
    CLI -> CLI: exit
else validation passed
    ArgumentParser -> User: parameters valid
    CLI -> ServerState: __init__(boss_alertness=80, cooldown=60)
    ServerState -> ServerState: stress_level=50, boss_alert_level=0
    CLI -> FastMCP: mcp.run(transport="stdio")
    FastMCP -> FastMCP: register tools
    FastMCP -> User: server ready
end
@enduml
```
