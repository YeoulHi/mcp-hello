# Spec 010: 검증 및 테스트

## Primary Actor
검증 시스템 / 테스트 관리자

## Precondition
- 서버가 구현 완료됨
- Python 3.11 환경 구성됨
- 모든 의존성 설치됨

## Trigger
자동 검증 스크립트 실행 또는 수동 테스트 시작

## Main Scenario
1. 테스트 환경 설정
2. 검증 항목별 테스트 실행
3. 각 테스트 결과 기록
4. 모든 필수 항목 통과 확인
5. 통과/실패 보고

## 필수 검증 항목 (미통과 시 즉시 실격)

### 1. 커맨드라인 파라미터 인식
- `--boss_alertness` 파라미터 인식
- `--boss_alertness_cooldown` 파라미터 인식
- 파라미터 범위 검증 (boss_alertness: 0-100, cooldown: >= 1)
- 기본값 적용 (파라미터 미제공 시)

### 2. MCP 서버 기본 동작
- `python main.py` 실행 가능
- stdio transport 정상 통신
- 모든 도구 정상 등록
- 서버 ready 상태 진입

### 3. 응답 형식 검증
- Break Summary 필드 포함
- Stress Level 필드 포함 (0-100 정수)
- Boss Alert Level 필드 포함 (0-5 정수)
- 정규표현식 파싱 가능성

## 필수 동작 검증

### 1. 스트레스 자동 증가
- 휴식 없이 1분 경과 시 Stress Level 1포인트 증가
- 여러 분 경과 시 누적 증가
- 최대값 100 제한

### 2. Boss Alert 확률적 증가
- boss_alertness=100일 때 항상 증가
- boss_alertness=50일 때 약 50% 확률 증가
- boss_alertness=0일 때 증가 안 함

### 3. Boss Alert 자동 감소
- cooldown 주기마다 1포인트 감소
- 파라미터 변경에 따른 감소 속도 변화
- 최소값 0 제한

### 4. 지연 처리
- Boss Alert Level 5일 때 20초 지연
- 지연 중 응답 대기
- 지연 후 정상 응답

## 테스트 시나리오

### 시나리오 1: 파라미터 검증
```bash
# 테스트 1-1: 유효한 파라미터
python main.py --boss_alertness 80 --boss_alertness_cooldown 60
# 예상: 서버 정상 시작

# 테스트 1-2: 범위 초과
python main.py --boss_alertness 150
# 예상: 에러 메시지, 서버 시작 안 함

# 테스트 1-3: 기본값
python main.py
# 예상: boss_alertness=50, cooldown=300으로 시작
```

### 시나리오 2: 연속 휴식 테스트
```
1. take_a_break 호출 (여러 번)
2. Boss Alert Level 상승 확인
3. 호출할 때마다 확률적 증가
```

### 시나리오 3: 스트레스 누적 테스트
```
1. 도구 호출로 Stress Level 감소
2. 1분 이상 대기
3. 다음 도구 호출 시 Stress Level 증가 확인
```

### 시나리오 4: 지연 테스트
```
1. Boss Alert Level을 5로 설정 (여러 도구 호출)
2. 도구 호출
3. 정확히 20초 지연 확인
4. 이후 응답 정상 반환
```

### 시나리오 5: Cooldown 테스트
```
1. --boss_alertness_cooldown 10 설정
2. Boss Alert Level을 5로 올림
3. 10초마다 1포인트 감소 확인
```

## Edge Cases 검증

### 범위 검증
- Stress Level: 음수 방지 (max(0, ...)), 초과 방지 (min(100, ...))
- Boss Alert Level: 음수 방지 (max(0, ...)), 초과 방지 (min(5, ...))

### 시간 검증
- 극단적 시간 경과 (1시간 이상): Stress Level 100으로 제한
- 매우 짧은 경과 시간 (1초): 변화 없음

### 파라미터 검증
- 문자열 입력: ArgumentParser 에러
- 음수 입력: 범위 검증 에러
- 실수 입력: int() 변환 후 동작

## Sequence Diagram
```plantuml
@startuml
participant Validator
participant Server
participant Test1 as "Test 1: Params"
participant Test2 as "Test 2: Stress"
participant Test3 as "Test 3: Boss Alert"
participant Test4 as "Test 4: Delay"
participant Reporter

Validator -> Test1: run parameter tests
Test1 -> Server: execute with various params
Server -> Test1: server status
Test1 -> Reporter: params test result

Validator -> Test2: run stress increase tests
Test2 -> Server: call tools, wait 1+ min
Server -> Test2: stress level updated
Test2 -> Reporter: stress test result

Validator -> Test3: run boss alert tests
Test3 -> Server: call tools multiple times
Server -> Test3: boss alert increased
Test3 -> Reporter: boss alert test result

Validator -> Test4: run delay tests
Test4 -> Server: set boss alert to 5, call tool
Server -> Test4: 20 second delay
Test4 -> Reporter: delay test result

Reporter -> Validator: all results
Validator -> Reporter: PASS or FAIL
@enduml
```
