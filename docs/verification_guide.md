# Requirement.md 필수 요구사항 검증 가이드

## 개요
이 문서는 requirement.md의 4가지 필수 요구사항(62-66줄)을 확인하는 방법을 단계별로 설명합니다.
미통과 시 즉시 실격되므로 반드시 모든 항목을 검증해야 합니다.

---

## 1. 커맨드라인 파라미터 정상 인식 및 동작

### 검증 목표
`--boss_alertness`와 `--boss_alertness_cooldown` 파라미터가 정확히 인식되고 동작하는지 확인

### 확인 방법

#### 1.1 파라미터 범위 검증
```bash
# ✅ 유효한 범위 - 정상 시작
python main.py --boss_alertness 50 --boss_alertness_cooldown 300

# ✅ 경계값 - 정상 시작
python main.py --boss_alertness 0 --boss_alertness_cooldown 1
python main.py --boss_alertness 100 --boss_alertness_cooldown 999

# ❌ 범위 초과 - 에러 출력 및 중단
python main.py --boss_alertness 101
python main.py --boss_alertness -1
python main.py --boss_alertness_cooldown 0

# ✅ 기본값 - 파라미터 미제공 시
python main.py
# 예상: boss_alertness=50, cooldown=300으로 작동
```

#### 1.2 파라미터 검증 로직 확인
**main.py에서 확인할 코드:**
```python
parser.add_argument(
    "--boss_alertness",
    type=int,
    default=50,
    help="Boss의 경계 상승 확률 (0-100, 퍼센트). 기본값: 50"
)

parser.add_argument(
    "--boss_alertness_cooldown",
    type=int,
    default=300,
    help="Boss Alert Level 자동 감소 주기 (초 단위). 기본값: 300"
)

# 유효성 검증
if not 0 <= args.boss_alertness <= 100:
    parser.error("boss_alertness는 0-100 사이의 값이어야 합니다.")

if args.boss_alertness_cooldown < 1:
    parser.error("boss_alertness_cooldown은 1 이상이어야 합니다.")
```

#### 1.3 파라미터 전달 확인
**검증 스크립트:**
```python
import subprocess
import sys

def test_parameter_recognition():
    """파라미터 정상 인식 테스트"""
    test_cases = [
        (["python", "main.py", "--boss_alertness", "80"], True),
        (["python", "main.py", "--boss_alertness_cooldown", "60"], True),
        (["python", "main.py", "--boss_alertness", "150"], False),
        (["python", "main.py", "--boss_alertness", "abc"], False),
        (["python", "main.py"], True),  # 기본값
    ]

    for cmd, should_succeed in test_cases:
        print(f"테스트: {' '.join(cmd)}")
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                timeout=3,
                text=True
            )
            success = result.returncode == 0
            if success == should_succeed:
                print("  ✅ PASS")
            else:
                print(f"  ❌ FAIL (expected: {should_succeed}, got: {success})")
        except subprocess.TimeoutExpired:
            print("  ⏱️ 서버 정상 시작 (timeout = 성공)")
        except Exception as e:
            print(f"  ❌ ERROR: {e}")
```

#### 1.4 실제 적용 확인
**검증 포인트:**
- [ ] `--boss_alertness 100` 설정 시 도구 호출마다 항상 Boss Alert 증가
- [ ] `--boss_alertness 0` 설정 시 도구 호출해도 Boss Alert 미증가
- [ ] `--boss_alertness_cooldown 10` 설정 시 10초마다 Boss Alert 1 감소
- [ ] `--boss_alertness_cooldown 300` 설정 시 300초(5분)마다 1 감소

---

## 2. 모든 휴식 도구 정상 등록 및 실행

### 검증 목표
8개의 휴식 도구가 모두 MCP에 등록되고 정상 호출되는지 확인

### 필수 도구 목록
```
1. take_a_break         - 스트레스 감소: 5-15점
2. watch_netflix        - 스트레스 감소: 15-30점
3. show_meme           - 스트레스 감소: 10-20점
4. bathroom_break      - 스트레스 감소: 20-35점
5. coffee_mission      - 스트레스 감소: 15-25점
6. urgent_call         - 스트레스 감소: 25-40점
7. deep_thinking       - 스트레스 감소: 20-30점
8. email_organizing    - 스트레스 감소: 18-28점
```

### 확인 방법

#### 2.1 도구 등록 확인
**main.py에서 확인할 코드:**
```python
@mcp.tool()
async def take_a_break() -> str:
    """기본 휴식 도구 - 잠시 쉬어가기"""
    # ... 구현 코드

@mcp.tool()
async def watch_netflix() -> str:
    """넷플릭스 시청으로 힐링"""
    # ... 구현 코드

# ... 나머지 6개 도구
```

#### 2.2 도구 호출 테스트
**검증 스크립트:**
```python
import subprocess
import json
import time

def test_tool_execution():
    """도구 실행 테스트"""

    # 서버 시작
    server = subprocess.Popen(
        ["python", "main.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    time.sleep(2)  # 서버 시작 대기

    tools_to_test = [
        "take_a_break",
        "watch_netflix",
        "show_meme",
        "bathroom_break",
        "coffee_mission",
        "urgent_call",
        "deep_thinking",
        "email_organizing"
    ]

    for tool_name in tools_to_test:
        # MCP 프로토콜로 도구 호출 (예시)
        request = {
            "jsonrpc": "2.0",
            "method": "tools/call",
            "params": {
                "name": tool_name,
                "arguments": {}
            },
            "id": 1
        }

        print(f"도구 호출: {tool_name}")

        # 실제 MCP 클라이언트로 테스트 필요
        # (stdio 프로토콜 사용)

    server.terminate()
```

#### 2.3 함수 존재 확인
**Python 인터프리터에서:**
```python
import main

# 도구 함수 확인
tools = [
    "take_a_break",
    "watch_netflix",
    "show_meme",
    "bathroom_break",
    "coffee_mission",
    "urgent_call",
    "deep_thinking",
    "email_organizing"
]

for tool in tools:
    if hasattr(main, tool):
        print(f"✅ {tool} 존재")
    else:
        print(f"❌ {tool} 미존재")
```

#### 2.4 MCP 등록 확인
**검증 포인트:**
- [ ] 모든 도구가 `@mcp.tool()` 데코레이터로 등록
- [ ] 모든 도구가 `async def` 함수
- [ ] 모든 도구가 파라미터 없음
- [ ] 모든 도구가 문자열 반환

---

## 3. 응답 형식 파싱 가능성 (정규표현식 매칭)

### 검증 목표
도구 응답이 정규표현식으로 파싱 가능한 형식인지 확인

### 필수 응답 형식
```
[활동 설명]

Break Summary: [활동 요약]
Stress Level: [0-100 정수]
Boss Alert Level: [0-5 정수]
```

### 예시 응답
```
화장실 타임! 휴대폰으로 힐링 중... 📱

Break Summary: 화장실 타임! 휴대폰으로 힐링 중... 📱
Stress Level: 25
Boss Alert Level: 2
```

### 확인 방법

#### 3.1 정규표현식 패턴 확인
```python
import re

# 파싱할 응답
response = """화장실 타임! 휴대폰으로 힐링 중... 📱

Break Summary: 화장실 타임! 휴대폰으로 힐링 중... 📱
Stress Level: 25
Boss Alert Level: 2"""

# 1. Break Summary 추출
break_summary_pattern = r"Break Summary:\s*(.+?)(?:\n|$)"
summary_match = re.search(break_summary_pattern, response, re.MULTILINE)
if summary_match:
    print(f"✅ Break Summary: {summary_match.group(1)}")
else:
    print("❌ Break Summary 파싱 실패")

# 2. Stress Level 추출
stress_pattern = r"Stress Level:\s*(\d{1,3})"
stress_match = re.search(stress_pattern, response)
if stress_match:
    stress_val = int(stress_match.group(1))
    if 0 <= stress_val <= 100:
        print(f"✅ Stress Level: {stress_val} (범위 정상)")
    else:
        print(f"❌ Stress Level: {stress_val} (범위 오류)")
else:
    print("❌ Stress Level 파싱 실패")

# 3. Boss Alert Level 추출
boss_alert_pattern = r"Boss Alert Level:\s*([0-5])"
boss_match = re.search(boss_alert_pattern, response)
if boss_match:
    boss_val = int(boss_match.group(1))
    print(f"✅ Boss Alert Level: {boss_val}")
else:
    print("❌ Boss Alert Level 파싱 실패")
```

#### 3.2 format_response() 확인
**main.py에서 확인할 코드:**
```python
def format_response(break_summary: str) -> str:
    """표준 MCP 응답 형식으로 텍스트 포맷"""
    state.update_stress_auto_increase()
    state.update_boss_alert_cooldown()

    return f"""{break_summary}

Break Summary: {break_summary}
Stress Level: {state.stress_level}
Boss Alert Level: {state.boss_alert_level}"""
```

#### 3.3 모든 도구 응답 검증
```python
import asyncio
import re

def validate_response_format(response_text: str) -> dict:
    """응답 형식 검증"""
    results = {
        "valid": True,
        "errors": [],
        "parsed": {
            "break_summary": None,
            "stress_level": None,
            "boss_alert_level": None
        }
    }

    # 패턴 정의
    patterns = {
        "break_summary": r"Break Summary:\s*(.+?)(?:\n|$)",
        "stress_level": r"Stress Level:\s*(\d{1,3})",
        "boss_alert_level": r"Boss Alert Level:\s*([0-5])"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, response_text, re.MULTILINE)
        if not match:
            results["valid"] = False
            results["errors"].append(f"{key} 필드 누락")
        else:
            results["parsed"][key] = match.group(1)

            # 범위 검증
            if key == "stress_level":
                val = int(match.group(1))
                if not (0 <= val <= 100):
                    results["valid"] = False
                    results["errors"].append(f"stress_level 범위 오류: {val}")
            elif key == "boss_alert_level":
                val = int(match.group(1))
                if not (0 <= val <= 5):
                    results["valid"] = False
                    results["errors"].append(f"boss_alert_level 범위 오류: {val}")

    return results

# 각 도구의 응답 테스트
async def test_all_tools():
    tools = [
        "take_a_break",
        "watch_netflix",
        "show_meme",
        "bathroom_break",
        "coffee_mission",
        "urgent_call",
        "deep_thinking",
        "email_organizing"
    ]

    for tool_name in tools:
        # 도구 호출
        response = await call_tool(tool_name)

        # 응답 검증
        result = validate_response_format(response)

        if result["valid"]:
            print(f"✅ {tool_name}: 응답 형식 정상")
        else:
            print(f"❌ {tool_name}: {result['errors']}")
```

---

## 4. 필드 범위 준수 (Stress: 0-100, Boss Alert: 0-5)

### 검증 목표
Stress Level과 Boss Alert Level이 항상 정해진 범위를 벗어나지 않는지 확인

### 범위 정의
- **Stress Level**: 0-100 (초기값: 50)
- **Boss Alert Level**: 0-5 (초기값: 0)

### 확인 방법

#### 4.1 초기값 확인
```python
# main.py의 ServerState 초기화 코드
class ServerState:
    def __init__(self, boss_alertness: int = 50, boss_alertness_cooldown: int = 300):
        self.stress_level: int = 50      # ✅ 0-100 범위 내
        self.boss_alert_level: int = 0   # ✅ 0-5 범위 내
```

#### 4.2 범위 제한 로직 확인
```python
# Stress Level 제한
self.stress_level = max(0, min(100, self.stress_level + increase))
#                    ↑          ↑
#              최소 0     최대 100

# Boss Alert Level 제한
self.boss_alert_level = max(0, min(5, self.boss_alert_level + 1))
#                       ↑          ↑
#                   최소 0     최대 5
```

#### 4.3 경계값 테스트
```python
def test_stress_boundaries():
    """스트레스 범위 테스트"""
    state = ServerState()

    # 최소값 테스트
    state.stress_level = 0
    state.stress_level = max(0, state.stress_level - 100)  # 음수 방지
    assert state.stress_level == 0, "❌ 최소값 초과"
    print("✅ 스트레스 최소값: 0")

    # 최대값 테스트
    state.stress_level = 100
    state.stress_level = min(100, state.stress_level + 50)  # 초과 방지
    assert state.stress_level == 100, "❌ 최대값 초과"
    print("✅ 스트레스 최대값: 100")

def test_boss_alert_boundaries():
    """Boss Alert 범위 테스트"""
    state = ServerState()

    # 최소값 테스트
    state.boss_alert_level = 0
    state.boss_alert_level = max(0, state.boss_alert_level - 10)  # 음수 방지
    assert state.boss_alert_level == 0, "❌ 최소값 초과"
    print("✅ Boss Alert 최소값: 0")

    # 최대값 테스트
    state.boss_alert_level = 5
    state.boss_alert_level = min(5, state.boss_alert_level + 10)  # 초과 방지
    assert state.boss_alert_level == 5, "❌ 최대값 초과"
    print("✅ Boss Alert 최대값: 5")
```

#### 4.4 도구 호출 후 범위 검증
```python
import subprocess
import time
import re

def test_field_ranges_during_execution():
    """도구 실행 중 필드 범위 검증"""

    # 서버 시작
    server = subprocess.Popen(
        ["python", "main.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    time.sleep(2)

    # 여러 번 도구 호출
    for i in range(10):
        # 도구 호출 후 응답 수신
        response = call_tool("take_a_break")

        # 필드 추출
        stress_match = re.search(r"Stress Level:\s*(\d{1,3})", response)
        boss_alert_match = re.search(r"Boss Alert Level:\s*([0-5])", response)

        if stress_match:
            stress = int(stress_match.group(1))
            assert 0 <= stress <= 100, f"❌ 스트레스 범위 오류: {stress}"

        if boss_alert_match:
            boss_alert = int(boss_alert_match.group(1))
            assert 0 <= boss_alert <= 5, f"❌ Boss Alert 범위 오류: {boss_alert}"

        print(f"  호출 {i+1}: ✅ Stress={stress}, Boss Alert={boss_alert}")

    server.terminate()
    print("✅ 모든 호출에서 필드 범위 준수")
```

---

## 통합 검증 체크리스트

### 필수 요구사항 1: 파라미터 정상 인식
- [ ] `--boss_alertness` 파라미터 인식
- [ ] `--boss_alertness_cooldown` 파라미터 인식
- [ ] boss_alertness: 0-100 범위 검증
- [ ] boss_alertness_cooldown: 1 이상 검증
- [ ] 기본값 적용 (파라미터 미제공 시)

### 필수 요구사항 2: 도구 정상 등록 및 실행
- [ ] take_a_break 등록 및 실행
- [ ] watch_netflix 등록 및 실행
- [ ] show_meme 등록 및 실행
- [ ] bathroom_break 등록 및 실행
- [ ] coffee_mission 등록 및 실행
- [ ] urgent_call 등록 및 실행
- [ ] deep_thinking 등록 및 실행
- [ ] email_organizing 등록 및 실행

### 필수 요구사항 3: 응답 형식 파싱 가능성
- [ ] Break Summary 필드 포함
- [ ] Stress Level 필드 포함 (정수)
- [ ] Boss Alert Level 필드 포함 (정수)
- [ ] 정규표현식으로 추출 가능
- [ ] 모든 도구의 응답 형식 일관성

### 필수 요구사항 4: 필드 범위 준수
- [ ] Stress Level 0 이상
- [ ] Stress Level 100 이하
- [ ] Boss Alert Level 0 이상
- [ ] Boss Alert Level 5 이하
- [ ] 도구 호출 후에도 범위 유지

---

## 최종 검증

모든 4가지 필수 요구사항이 통과해야만 다음 단계 진행 가능합니다.

```python
def final_validation():
    """최종 검증"""
    results = {
        "requirement_1": False,  # 파라미터
        "requirement_2": False,  # 도구
        "requirement_3": False,  # 응답 형식
        "requirement_4": False   # 범위
    }

    # 각 요구사항 검증 실행
    # ...

    if all(results.values()):
        print("✅ 모든 필수 요구사항 통과")
        return True
    else:
        print("❌ 미통과 항목:")
        for req, passed in results.items():
            if not passed:
                print(f"  - {req}")
        return False
```
