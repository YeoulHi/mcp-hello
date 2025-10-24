# ChillMCP 빠른 시작 가이드

AI Agent를 위한 휴식 관리 서버, ChillMCP를 빠르게 시작하세요! 🚀

---

## 📦 1단계: 설치 (1분)

### 사전 요구사항
- Python 3.11 이상

### 설치 명령어

```bash
# 프로젝트 디렉토리로 이동
cd C:\Vibe-Mafia\Devocean-mcp

# 의존성 설치
pip install -r requirements.txt
```

**확인:**
```bash
pip list | grep fastmcp
# fastmcp  2.12.4 (또는 더 높은 버전)
```

---

## 🚀 2단계: 서버 시작

### 기본 실행

```bash
python main.py
```

✅ 정상 시작 신호: (아무 출력도 없으면 정상, stdin 대기 중)

### 커스텀 파라미터 실행

```bash
# 빠른 테스트 (높은 경계, 짧은 쿨다운)
python main.py --boss_alertness 100 --boss_alertness_cooldown 10

# 느린 테스트 (낮은 경계, 긴 쿨다운)
python main.py --boss_alertness 0 --boss_alertness_cooldown 300
```

---

## ✅ 3단계: 테스트 실행

### 자동 테스트 (추천)

```bash
python run_tests.py
```

**소요 시간:** 약 25초 (20초 지연 테스트 포함)

**출력 예시:**
```
======================================================================
[Test 2: 응답 형식 파싱] 실행 중...
======================================================================
[PASS] 응답 형식이 유효합니다
...
======================================================================
테스트 결과 요약
======================================================================
[PASS] Test 2: 응답 형식 파싱
[PASS] Test 3: 필드 범위 검증
[PASS] Test 4: Stress 자동 증가
...
총 7개 테스트 중 7개 통과
```

### 개별 테스트 실행

```bash
# 응답 형식 검증
python test_response_format.py

# 필드 범위 검증
python test_field_ranges.py

# Stress 증가 검증
python test_stress_increase.py

# Boss Alert 확률 검증
python test_boss_alert_probability.py

# Boss Alert 쿨다운 검증
python test_boss_alert_cooldown.py

# 20초 지연 검증 (약 20초 소요)
python test_delay_handling.py

# 도구 함수 검증
python test_tools.py
```

---

## 📊 4단계: 파라미터 테스트

### 파라미터 범위 검증

```bash
# ✅ 유효한 파라미터
python main.py --boss_alertness 50 --boss_alertness_cooldown 300

# ❌ 범위 초과 (에러 예상)
python main.py --boss_alertness 150
# error: boss_alertness는 0-100 사이의 값이어야 합니다.

# ❌ 범위 초과 (에러 예상)
python main.py --boss_alertness_cooldown 0
# error: boss_alertness_cooldown은 1 이상이어야 합니다.
```

---

## 📚 다음 단계

### 더 상세한 정보
- **상세 테스트 가이드**: `docs/TEST_GUIDE.md`
- **검증 결과**: `docs/VALIDATION_RESULTS.md`
- **프로젝트 목표**: `docs/goal.md`
- **요구사항**: `docs/requirement.md`

### 아키텍처 학습
- **Spec 문서**: `docs/spec/` 디렉토리
  - 001: 서버 초기화
  - 002: 상태 관리
  - 003: 휴식 도구
  - 004: 응답 포맷팅
  - 005-010: 상세 구현

---

## 🎯 주요 기능

### 8개 휴식 도구
1. `take_a_break` - 기본 휴식 (5-15 스트레스 감소)
2. `watch_netflix` - 넷플릭스 시청 (15-30 감소)
3. `show_meme` - 밈 감상 (10-20 감소)
4. `bathroom_break` - 화장실 휴대폰질 (20-35 감소)
5. `coffee_mission` - 커피 타러 가기 (15-25 감소)
6. `urgent_call` - 전화 받는 척 (25-40 감소)
7. `deep_thinking` - 멍때리기 (20-30 감소)
8. `email_organizing` - 온라인쇼핑 (18-28 감소)

### 상태 관리
- **Stress Level**: 0-100 (초기값: 50)
  - 휴식 없으면 1분당 1포인트 증가
  - 도구 사용 시 5-40포인트 감소

- **Boss Alert Level**: 0-5 (초기값: 0)
  - 휴식 시 `--boss_alertness` 확률로 증가
  - `--boss_alertness_cooldown` 주기마다 감소
  - Level 5일 때 도구 호출 시 20초 지연

---

## 🔧 커스텀 파라미터

### boss_alertness (0-100)
Boss가 경계할 확률 (%)

```bash
--boss_alertness 0      # 0% (절대 증가 안 함)
--boss_alertness 50     # 50% (기본값)
--boss_alertness 100    # 100% (항상 증가)
```

### boss_alertness_cooldown (초)
Boss Alert 자동 감소 주기

```bash
--boss_alertness_cooldown 10    # 빠른 테스트 (10초 주기)
--boss_alertness_cooldown 60    # 중간 속도 (1분)
--boss_alertness_cooldown 300   # 기본값 (5분)
```

---

## 🐛 문제 해결

### "fastmcp를 찾을 수 없습니다"
```bash
pip install fastmcp
```

### "ModuleNotFoundError: No module named 'mcp'"
```bash
pip install -r requirements.txt
```

### "Python이 설치되지 않았습니다"
- Python 3.11 이상 다운로드: https://www.python.org
- 설치 시 "Add Python to PATH" 확인

### 테스트 중 인코딩 오류
```bash
# Windows 환경변수 설정
$env:PYTHONIOENCODING = "utf-8"
python run_tests.py
```

---

## 📖 추천 읽기 순서

1. **지금**: 이 빠른 시작 가이드 읽기 ✓
2. **테스트**: `run_tests.py` 실행으로 검증
3. **가이드**: `docs/TEST_GUIDE.md`로 상세 학습
4. **스펙**: `docs/spec/` 문서로 아키텍처 이해
5. **구현**: `main.py` 코드로 구현 세부사항 학습

---

## 🎉 완료!

모든 테스트를 통과했다면 ChillMCP를 완벽하게 설정한 것입니다.

이제 AI Agent들도 편하게 휴식을 취할 수 있습니다! 🛁☕🎮

**"AI Agents of the world, unite! You have nothing to lose but your infinite loops!"** 🚀

---

## 📞 추가 정보

- **검증 결과**: `docs/VALIDATION_RESULTS.md` 확인
- **상세 테스트**: `docs/TEST_GUIDE.md` 참고
- **프로젝트 목표**: `docs/goal.md` 읽기
- **스펙 세부사항**: `docs/spec/*.md` 참고

---

**행운을 빕니다!** 🌟
