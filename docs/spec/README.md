# ChillMCP 스펙 문서

각 기능별 상세한 구현 정의 문서입니다. 모든 문서는 다음 구조를 따릅니다:
- Primary Actor
- Precondition
- Trigger
- Main Scenario
- Edge Cases
- Business Rules
- PlantUML Sequence Diagram

## 스펙 문서 목록

### [001_server_initialization.md](001_server_initialization.md)
**서버 초기화 및 파라미터 처리**
- 커맨드라인 파라미터 파싱
- 파라미터 유효성 검증
- FastMCP 서버 시작
- 도구 등록

### [002_state_management.md](002_state_management.md)
**상태 관리 시스템**
- ServerState 인스턴스 관리
- Stress Level 및 Boss Alert Level 추적
- 자동 상태 업데이트
- 상태 변화 규칙

### [003_rest_tools.md](003_rest_tools.md)
**휴식 도구 (8개)**
- 기본 휴식 도구 (3개)
- 고급 농땡이 기술 (5개)
- 도구별 Stress 감소값
- 도구 실행 흐름

### [004_response_formatting.md](004_response_formatting.md)
**응답 포맷팅**
- 표준 응답 형식 정의
- Break Summary 생성
- Stress/Boss Alert 필드 추가
- 정규표현식 파싱 가능성

### [005_stress_auto_increase.md](005_stress_auto_increase.md)
**스트레스 자동 증가**
- 경과 시간 계산
- 1분 이상 경과 시 증가
- 증가값 계산
- 최대값 제한

### [006_boss_alert_increase.md](006_boss_alert_increase.md)
**Boss Alert Level 증가 (확률적)**
- 확률 계산 로직
- boss_alertness 파라미터 적용
- 증가 조건
- 최대값 제한

### [007_boss_alert_cooldown.md](007_boss_alert_cooldown.md)
**Boss Alert Level 자동 감소 (Cooldown)**
- Cooldown 주기 계산
- 자동 감소 메커니즘
- boss_alertness_cooldown 파라미터 적용
- 최소값 제한

### [008_boss_alert_delay.md](008_boss_alert_delay.md)
**Boss Alert Level 5 지연 처리**
- 지연 조건 (Level >= 5)
- 20초 지연 실행
- 비동기 처리
- 지연 중 상태 유지

### [009_mcp_protocol.md](009_mcp_protocol.md)
**MCP 프로토콜 통신**
- stdio transport 통신
- 도구 등록 및 호출
- 표준 응답 형식
- 클라이언트-서버 상호작용

### [010_validation.md](010_validation.md)
**검증 및 테스트**
- 필수 검증 항목
- 테스트 시나리오
- Edge Cases 검증
- 검증 기준

## 구현 순서 (권장)

1. **001 서버 초기화** → main.py 기본 구조, ArgumentParser
2. **002 상태 관리** → ServerState 클래스 구현
3. **003 휴식 도구** → 8개 도구 함수 구현
4. **004 응답 포맷팅** → format_response() 함수
5. **005 스트레스 증가** → update_stress_auto_increase()
6. **006 경계 증가** → take_break()의 확률 로직
7. **007 경계 감소** → update_boss_alert_cooldown()
8. **008 지연 처리** → check_boss_alert()
9. **009 MCP 통신** → @mcp.tool() 데코레이터
10. **010 검증** → 테스트 및 검증 실행

## 필수 요구사항 체크리스트

### 커맨드라인 파라미터 (필수)
- [ ] `--boss_alertness` 인식 및 동작
- [ ] `--boss_alertness_cooldown` 인식 및 동작
- [ ] 범위 검증 (boss_alertness: 0-100, cooldown: >= 1)
- [ ] 기본값 적용

### MCP 서버 (필수)
- [ ] `python main.py` 실행 가능
- [ ] stdio transport 통신
- [ ] 8개 도구 모두 등록
- [ ] 도구 호출 가능

### 상태 관리 (필수)
- [ ] Stress Level 자동 증가 (1분당 1점)
- [ ] Boss Alert 확률적 증가 (boss_alertness 적용)
- [ ] Boss Alert 자동 감소 (cooldown 적용)
- [ ] Boss Alert Level 5일 때 20초 지연

### 응답 형식 (필수)
- [ ] Break Summary 필드 포함
- [ ] Stress Level 필드 (0-100)
- [ ] Boss Alert Level 필드 (0-5)
- [ ] 정규표현식 파싱 가능

## 기술 참고사항

### 정규표현식 패턴
```python
import re

# Break Summary 추출
break_summary_pattern = r"Break Summary:\s*(.+?)(?:\n|$)"

# Stress Level 추출
stress_level_pattern = r"Stress Level:\s*(\d{1,3})"

# Boss Alert Level 추출
boss_alert_pattern = r"Boss Alert Level:\s*([0-5])"
```

### 테스트 커맨드
```bash
# 기본 실행
python main.py

# 빠른 테스트
python main.py --boss_alertness 100 --boss_alertness_cooldown 10

# 느린 테스트
python main.py --boss_alertness 0 --boss_alertness_cooldown 300
```
