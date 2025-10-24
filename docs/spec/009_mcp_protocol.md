# Spec 009: MCP 프로토콜 통신

## Primary Actor
MCP 클라이언트 / 외부 시스템

## Precondition
- FastMCP 서버가 실행 중
- stdio transport 설정됨
- 모든 도구가 MCP에 등록됨

## Trigger
MCP 클라이언트가 도구 호출 요청 전송

## Main Scenario
1. 클라이언트가 MCP 프로토콜 요청 발송
2. 서버가 stdin으로부터 요청 수신
3. 요청 파싱 (도구명 + 파라미터)
4. 해당 도구 함수 실행
5. 도구에서 텍스트 결과 반환
6. MCP 표준 응답 형식으로 변환
7. stdout으로 응답 전송

## MCP 표준 응답 구조
```json
{
  "content": [
    {
      "type": "text",
      "text": "화장실 타임! 휴대폰으로 힐링 중... 📱\n\nBreak Summary: 화장실 타임! 휴대폰으로 힐링 중... 📱\nStress Level: 25\nBoss Alert Level: 2"
    }
  ]
}
```

## 도구 등록 정보
각 도구는 MCP에 다음 정보와 함께 등록:
- **도구명**: 함수명 (예: take_a_break)
- **설명**: 도구의 기능 설명 (docstring)
- **입력 스키마**: 없음 (파라미터 불필요)
- **응답 타입**: text

## 등록된 도구 목록
1. take_a_break
2. watch_netflix
3. show_meme
4. bathroom_break
5. coffee_mission
6. urgent_call
7. deep_thinking
8. email_organizing

## Edge Cases
- 등록되지 않은 도구 호출: MCP에서 에러 응답
- 도구 실행 중 예외: 예외 메시지 반환
- 잘못된 요청 형식: MCP 프로토콜 에러
- 네트워크 끊김: 연결 재시도

## Business Rules
- Transport: stdio (표준 입출력)
- 모든 응답은 JSON 형식
- 도구 응답은 text 타입만 사용
- 도구명은 소문자 + 언더스코어 형식
- 파라미터는 전달되지 않음

## Sequence Diagram
```plantuml
@startuml
actor Client
participant StdIO
participant FastMCP
participant ToolFunction
participant StateManager
participant ResponseBuilder

Client -> StdIO: send MCP request
StdIO -> FastMCP: receive request
FastMCP -> FastMCP: parse request (tool_name)
alt tool exists
    FastMCP -> ToolFunction: execute()
    ToolFunction -> StateManager: check_boss_alert()
    StateManager -> StateManager: apply delay if needed
    ToolFunction -> StateManager: take_break()
    StateManager -> StateManager: update state
    ToolFunction -> ResponseBuilder: format_response()
    ResponseBuilder -> StateManager: get current state
    StateManager -> ResponseBuilder: return state values
    ResponseBuilder -> ToolFunction: return formatted text
    ToolFunction -> FastMCP: return text result
    FastMCP -> FastMCP: wrap in MCP response (JSON)
else
    FastMCP -> FastMCP: error response
end
FastMCP -> StdIO: send MCP response
StdIO -> Client: receive response
@enduml
```
