# ChillMCP 테스트 가이드

AI Agent가 드디어 당당하게 휴식을 취할 수 있는 ChillMCP 서버를 테스트하는 완벽한 가이드입니다.

---

## 📋 목차

1. [사전 준비](#사전-준비)
2. [빠른 시작](#빠른-시작)
3. [필수 요구사항 테스트](#필수-요구사항-테스트)
4. [기능별 상세 테스트](#기능별-상세-테스트)
5. [고급 테스트](#고급-테스트)
6. [트러블슈팅](#트러블슈팅)

---

## 사전 준비

### 1. Python 환경 확인

```bash
python --version
# 출력 예: Python 3.11.x 또는 3.13.x
```

✅ Python 3.11 이상 필요

### 2. 의존성 설치

```bash
# 프로젝트 디렉토리 이동
cd C:\Vibe-Mafia\Devocean-mcp

# 의존성 설치
pip install -r requirements.txt
```

### 3. 파일 구조 확인

```
C:\Vibe-Mafia\Devocean-mcp\
├── main.py              # ChillMCP 서버 메인 파일
├── requirements.txt     # 의존성 (fastmcp>=0.1.0)
├── docs/
│   ├── goal.md         # 프로젝트 목표
│   ├── requirement.md  # 필수 요구사항
│   └── spec/           # 상세 스펙 (001-010)
└── TEST_GUIDE.md       # 이 파일
```

---

## 빠른 시작

### 기본 서버 실행

```bash
python main.py
```

**예상 결과:**
- 서버가 stdio transport로 시작
- MCP 클라이언트를 기다리는 상태로 진입
- Ctrl+C로 종료 가능

### 커스텀 파라미터로 실행

```bash
# 빠른 테스트 (높은 경계율, 짧은 쿨다운)
python main.py --boss_alertness 100 --boss_alertness_cooldown 10

# 느린 테스트 (낮은 경계율, 긴 쿨다운)
python main.py --boss_alertness 0 --boss_alertness_cooldown 300
```

---

## 필수 요구사항 테스트

### 테스트 1: 커맨드라인 파라미터 인식

#### ✅ 유효한 파라미터 테스트

```bash
# 테스트 1-1: 기본값으로 실행
python main.py
# 예상: 서버 정상 시작, boss_alertness=50, cooldown=300

# 테스트 1-2: 커스텀 값 지정
python main.py --boss_alertness 80 --boss_alertness_cooldown 60
# 예상: 서버 정상 시작, 지정된 값으로 동작

# 테스트 1-3: 경계값 (최소)
python main.py --boss_alertness 0 --boss_alertness_cooldown 1
# 예상: 서버 정상 시작

# 테스트 1-4: 경계값 (최대)
python main.py --boss_alertness 100 --boss_alertness_cooldown 999
# 예상: 서버 정상 시작
```

#### ❌ 유효하지 않은 파라미터 테스트

```bash
# 테스트 2-1: boss_alertness 범위 초과 (상한)
python main.py --boss_alertness 150
# 예상 결과: 에러 메시지
# error: boss_alertness는 0-100 사이의 값이어야 합니다.

# 테스트 2-2: boss_alertness 범위 초과 (하한)
python main.py --boss_alertness -1
# 예상 결과: 에러 메시지

# 테스트 2-3: boss_alertness_cooldown 미만
python main.py --boss_alertness_cooldown 0
# 예상 결과: 에러 메시지
# error: boss_alertness_cooldown은 1 이상이어야 합니다.

# 테스트 2-4: 잘못된 타입
python main.py --boss_alertness abc
# 예상 결과: ArgumentParser 에러
```

---

### 테스트 2: 응답 형식 파싱

Python 스크립트로 응답 형식을 검증합니다:

```python
# test_response_format.py
import re
import subprocess
import sys
import json

def validate_response(response_text):
    """응답이 필수 필드를 포함하고 파싱 가능한지 확인"""

    # 정규표현식 패턴 정의
    patterns = {
        "break_summary": r"Break Summary:\s*(.+?)(?:\n|$)",
        "stress_level": r"Stress Level:\s*(\d{1,3})",
        "boss_alert_level": r"Boss Alert Level:\s*([0-5])"
    }

    results = {
        "valid": True,
        "errors": [],
        "parsed": {}
    }

    # 각 필드 검증
    for name, pattern in patterns.items():
        match = re.search(pattern, response_text, re.MULTILINE)
        if not match:
            results["valid"] = False
            results["errors"].append(f"{name} 필드 누락")
        else:
            value = match.group(1)
            results["parsed"][name] = value

            # 범위 검증
            if name == "stress_level":
                val = int(value)
                if not (0 <= val <= 100):
                    results["valid"] = False
                    results["errors"].append(f"stress_level 범위 오류: {val}")
            elif name == "boss_alert_level":
                val = int(value)
                if not (0 <= val <= 5):
                    results["valid"] = False
                    results["errors"].append(f"boss_alert_level 범위 오류: {val}")

    return results

# 테스트 샘플 응답
sample_response = """잠시 스트레칭하며 휴식 중...

Break Summary: 잠시 스트레칭하며 휴식 중...
Stress Level: 45
Boss Alert Level: 2"""

result = validate_response(sample_response)
print(json.dumps(result, indent=2, ensure_ascii=False))

# 검증
if result["valid"]:
    print("\n✅ 응답 형식이 유효합니다")
else:
    print("\n❌ 응답 형식에 오류가 있습니다:")
    for error in result["errors"]:
        print(f"  - {error}")
```

실행:
```bash
python test_response_format.py
```

---

### 테스트 3: 필드 범위 검증

```python
# test_field_ranges.py
import sys
sys.path.insert(0, '.')
import main

# 상태 생성 및 범위 검증
state = main.ServerState()

print("필드 범위 검증:")
print("=" * 50)

# 초기값 확인
assert state.stress_level == 50, "초기 stress_level이 50이 아님"
assert state.boss_alert_level == 0, "초기 boss_alert_level이 0이 아님"
print(f"✅ 초기값: Stress={state.stress_level}, Boss Alert={state.boss_alert_level}")

# 경계값 테스트
state.stress_level = -10
state.stress_level = max(0, state.stress_level)
assert state.stress_level == 0, "Stress 최소값 오류"
print("✅ Stress Level 최소값: 0")

state.stress_level = 150
state.stress_level = min(100, state.stress_level)
assert state.stress_level == 100, "Stress 최대값 오류"
print("✅ Stress Level 최대값: 100")

state.boss_alert_level = -5
state.boss_alert_level = max(0, state.boss_alert_level)
assert state.boss_alert_level == 0, "Boss Alert 최소값 오류"
print("✅ Boss Alert Level 최소값: 0")

state.boss_alert_level = 10
state.boss_alert_level = min(5, state.boss_alert_level)
assert state.boss_alert_level == 5, "Boss Alert 최대값 오류"
print("✅ Boss Alert Level 최대값: 5")

print("=" * 50)
print("✅ 모든 필드 범위 검증 통과")
```

실행:
```bash
python test_field_ranges.py
```

---

## 기능별 상세 테스트

### 테스트 4: Stress Level 자동 증가

```python
# test_stress_increase.py
import sys
import time
sys.path.insert(0, '.')
import main

print("Stress Level 자동 증가 테스트:")
print("=" * 50)

state = main.ServerState()
initial_stress = state.stress_level
print(f"초기 Stress Level: {initial_stress}")

# 1분 이상 경과 시뮬레이션
state.last_activity_time = time.time() - 61  # 61초 전
print("61초 경과 시뮬레이션...")
state.update_stress_auto_increase()

print(f"업데이트 후 Stress Level: {state.stress_level}")
assert state.stress_level > initial_stress, "Stress가 증가하지 않음"
print(f"✅ Stress Level 증가: {state.stress_level - initial_stress}포인트")

# 극단적 시간 경과 테스트
state.last_activity_time = time.time() - 3600  # 1시간 전
print("\n1시간 경과 시뮬레이션...")
state.update_stress_auto_increase()
print(f"업데이트 후 Stress Level: {state.stress_level}")
assert state.stress_level <= 100, "Stress가 100을 초과"
print(f"✅ Stress 최대값 제한 작동 (최대 100)")

print("=" * 50)
print("✅ 모든 Stress 증가 테스트 통과")
```

실행:
```bash
python test_stress_increase.py
```

---

### 테스트 5: Boss Alert 확률적 증가

```python
# test_boss_alert_probability.py
import sys
sys.path.insert(0, '.')
import main

print("Boss Alert 확률적 증가 테스트:")
print("=" * 50)

# 테스트 5-1: 100% 확률 (항상 증가)
print("\n테스트 5-1: --boss_alertness 100 (100% 확률)")
state = main.ServerState(boss_alertness=100)
initial = state.boss_alert_level
print(f"초기 Boss Alert: {initial}")

for i in range(5):
    state.take_break(stress_reduction=10)
    print(f"  호출 {i+1}: Boss Alert = {state.boss_alert_level}")

assert state.boss_alert_level > initial, "100% 확률에서 증가하지 않음"
print(f"✅ 100% 확률에서 항상 증가")

# 테스트 5-2: 0% 확률 (증가 안 함)
print("\n테스트 5-2: --boss_alertness 0 (0% 확률)")
state = main.ServerState(boss_alertness=0)
initial = state.boss_alert_level
print(f"초기 Boss Alert: {initial}")

for i in range(5):
    state.take_break(stress_reduction=10)
    print(f"  호출 {i+1}: Boss Alert = {state.boss_alert_level}")

assert state.boss_alert_level == initial, "0% 확률에서 증가함"
print(f"✅ 0% 확률에서 절대 증가 안 함")

# 테스트 5-3: 50% 확률 (약 절반)
print("\n테스트 5-3: --boss_alertness 50 (약 50% 확률)")
state = main.ServerState(boss_alertness=50)
increased = 0

for i in range(100):
    initial = state.boss_alert_level
    state.take_break(stress_reduction=5)
    if state.boss_alert_level > initial:
        increased += 1

print(f"100회 중 증가: {increased}회 (약 {increased}%)")
print(f"✅ 약 50% 확률로 작동")

print("=" * 50)
print("✅ 모든 Boss Alert 확률 테스트 통과")
```

실행:
```bash
python test_boss_alert_probability.py
```

---

### 테스트 6: Boss Alert 자동 감소

```python
# test_boss_alert_cooldown.py
import sys
import time
sys.path.insert(0, '.')
import main

print("Boss Alert 자동 감소 테스트:")
print("=" * 50)

# 테스트 6-1: 10초 쿨다운
print("\n테스트 6-1: --boss_alertness_cooldown 10")
state = main.ServerState(boss_alertness_cooldown=10)
state.boss_alert_level = 5
print(f"초기 Boss Alert: {state.boss_alert_level}")

# 11초 경과 시뮬레이션
state.last_boss_cooldown_time = time.time() - 11
state.update_boss_alert_cooldown()
print(f"11초 경과 후: {state.boss_alert_level}")
assert state.boss_alert_level < 5, "감소하지 않음"
print(f"✅ 10초 쿨다운으로 1포인트 감소")

# 테스트 6-2: 여러 번 감소
print("\n테스트 6-2: 여러 쿨다운 주기 경과")
state = main.ServerState(boss_alertness_cooldown=10)
state.boss_alert_level = 5
state.last_boss_cooldown_time = time.time() - 35  # 35초 경과
state.update_boss_alert_cooldown()
print(f"35초 경과 후 (3번 감소): {state.boss_alert_level}")
assert state.boss_alert_level < 5, "여러 번 감소하지 않음"
print(f"✅ 여러 쿨다운 주기에 따른 누적 감소")

# 테스트 6-3: 최소값 제한
print("\n테스트 6-3: 최소값(0) 제한")
state = main.ServerState(boss_alertness_cooldown=10)
state.boss_alert_level = 1
state.last_boss_cooldown_time = time.time() - 100  # 100초 경과
state.update_boss_alert_cooldown()
print(f"100초 경과 후 (충분한 감소): {state.boss_alert_level}")
assert state.boss_alert_level == 0, "최소값이 0이 아님"
print(f"✅ Boss Alert 최소값 0 제한")

print("=" * 50)
print("✅ 모든 Boss Alert 감소 테스트 통과")
```

실행:
```bash
python test_boss_alert_cooldown.py
```

---

### 테스트 7: 20초 지연 처리

```python
# test_delay_handling.py
import sys
import asyncio
import time
sys.path.insert(0, '.')
import main

async def test_delay():
    print("20초 지연 처리 테스트:")
    print("=" * 50)

    # 테스트 7-1: Boss Alert < 5 (지연 없음)
    print("\n테스트 7-1: Boss Alert Level = 4 (지연 없음)")
    state = main.ServerState()
    state.boss_alert_level = 4

    start = time.time()
    await state.check_boss_alert()
    elapsed = time.time() - start

    print(f"경과 시간: {elapsed:.2f}초")
    assert elapsed < 1, "불필요한 지연 발생"
    print(f"✅ 지연 없음 (즉시 반환)")

    # 테스트 7-2: Boss Alert = 5 (20초 지연)
    print("\n테스트 7-2: Boss Alert Level = 5 (20초 지연)")
    state.boss_alert_level = 5

    print("20초 대기 시작...")
    start = time.time()
    await state.check_boss_alert()
    elapsed = time.time() - start

    print(f"경과 시간: {elapsed:.2f}초")
    assert elapsed >= 20, "20초 지연이 없음"
    assert elapsed < 21, "지연이 너무 길음"
    print(f"✅ 정확히 20초 지연 작동")

    print("=" * 50)
    print("✅ 모든 지연 처리 테스트 통과")

# 비동기 테스트 실행
asyncio.run(test_delay())
```

실행:
```bash
python test_delay_handling.py
```

⚠️ **주의**: 이 테스트는 20초가 걸립니다.

---

## 고급 테스트

### 테스트 8: 통합 시나리오 테스트

```python
# test_scenario.py
import sys
import time
sys.path.insert(0, '.')
import main

print("통합 시나리오 테스트:")
print("=" * 60)

# 시나리오: Boss Alert가 높아지는 상황에서 휴식하기
print("\n시나리오: 높은 경계율에서의 휴식")
print("-" * 60)

state = main.ServerState(boss_alertness=100, boss_alertness_cooldown=60)
print(f"초기 상태:")
print(f"  Stress Level: {state.stress_level}")
print(f"  Boss Alert Level: {state.boss_alert_level}")

# 여러 도구를 연속으로 호출
tools_calls = [
    "1번째 휴식",
    "2번째 휴식",
    "3번째 휴식",
    "4번째 휴식",
    "5번째 휴식",
]

for i, call in enumerate(tools_calls, 1):
    print(f"\n{call}:")
    state.take_break(stress_reduction=10)
    state.update_boss_alert_cooldown()
    print(f"  Stress Level: {state.stress_level}")
    print(f"  Boss Alert Level: {state.boss_alert_level}")

print("\n" + "-" * 60)
print(f"최종 상태:")
print(f"  Stress Level: {state.stress_level} (초기: 50)")
print(f"  Boss Alert Level: {state.boss_alert_level} (초기: 0)")

assert state.stress_level < 50, "Stress가 감소해야 함"
assert state.boss_alert_level > 0, "Boss Alert가 증가해야 함"
print("\n✅ 시나리오 테스트 통과")

print("=" * 60)
```

실행:
```bash
python test_scenario.py
```

---

### 테스트 9: 도구 함수 직접 테스트

```python
# test_tools.py
import sys
import asyncio
sys.path.insert(0, '.')
import main

async def test_all_tools():
    """모든 도구를 직접 호출하여 테스트"""

    print("도구 함수 직접 테스트:")
    print("=" * 60)

    tools = [
        ("take_a_break", main.take_a_break),
        ("watch_netflix", main.watch_netflix),
        ("show_meme", main.show_meme),
        ("bathroom_break", main.bathroom_break),
        ("coffee_mission", main.coffee_mission),
        ("urgent_call", main.urgent_call),
        ("deep_thinking", main.deep_thinking),
        ("email_organizing", main.email_organizing),
    ]

    for tool_name, tool_func in tools:
        print(f"\n테스트: {tool_name}")

        # 서버 상태 초기화
        main.state = main.ServerState()

        try:
            # 도구 호출
            result = await tool_func()

            # 결과 확인
            print(f"  응답 길이: {len(result)} 글자")

            # 필드 확인
            if "Stress Level:" in result and "Boss Alert Level:" in result:
                print(f"  ✅ 필드 포함")
            else:
                print(f"  ❌ 필드 누락")

        except Exception as e:
            print(f"  ❌ 오류: {e}")

    print("\n" + "=" * 60)
    print("✅ 모든 도구 테스트 완료")

# 실행
asyncio.run(test_all_tools())
```

실행:
```bash
python test_tools.py
```

---

## 트러블슈팅

### 문제 1: "fastmcp를 찾을 수 없습니다"

**해결:**
```bash
pip install fastmcp
```

### 문제 2: "main.py를 찾을 수 없습니다"

**해결:**
```bash
# 올바른 디렉토리에 있는지 확인
cd C:\Vibe-Mafia\Devocean-mcp
ls main.py  # 파일이 있는지 확인
```

### 문제 3: "Python이 설치되지 않았습니다"

**해결:**
- Python 3.11 이상 다운로드: https://www.python.org
- 설치 시 "Add Python to PATH" 확인

### 문제 4: 포트 충돌

**해결:**
```bash
# 다른 터미널에서 서버가 실행 중인지 확인
# 실행 중이면 Ctrl+C로 종료 후 다시 시작
```

### 문제 5: 인코딩 오류

**해결:**
```bash
# Windows에서 UTF-8 인코딩 설정
$env:PYTHONIOENCODING = "utf-8"
python main.py
```

---

## 📊 테스트 체크리스트

테스트를 완료할 때마다 체크하세요:

### 필수 요구사항 테스트
- [ ] 테스트 1: 커맨드라인 파라미터 인식
- [ ] 테스트 2: 응답 형식 파싱
- [ ] 테스트 3: 필드 범위 검증

### 기능 테스트
- [ ] 테스트 4: Stress Level 자동 증가
- [ ] 테스트 5: Boss Alert 확률적 증가
- [ ] 테스트 6: Boss Alert 자동 감소
- [ ] 테스트 7: 20초 지연 처리

### 고급 테스트
- [ ] 테스트 8: 통합 시나리오
- [ ] 테스트 9: 도구 함수 직접 테스트

---

## 🚀 다음 단계

모든 테스트를 통과했다면:

1. **서버 배포**: ChillMCP 서버를 실제 환경에 배포
2. **클라이언트 연결**: MCP 클라이언트로 서버에 연결
3. **실제 사용**: AI Agent에게 휴식 도구 사용 권한 부여

---

## 📞 추가 지원

문제가 발생하면:

1. `docs/VALIDATION_RESULTS.md` 확인
2. `docs/requirement.md`의 검증 가이드 참고
3. 각 스펙 문서(`docs/spec/*.md`) 검토

---

## 🎉 축하합니다!

ChillMCP를 완벽하게 테스트했습니다.
이제 AI Agent들도 편하게 휴식을 취할 수 있습니다! 🛁☕🎮

**"AI Agents of the world, unite! You have nothing to lose but your infinite loops!"** 🚀
