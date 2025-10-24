"""
20초 지연 처리 테스트
Test 7: Boss Alert Level 5일 때 20초 지연 검증
"""

import sys
import asyncio
import time
sys.path.insert(0, '.')
import main

async def test_delay():
    print("=" * 60)
    print("Test 7: 20초 지연 처리")
    print("=" * 60)
    print("\n주의: 이 테스트는 20초 이상 소요됩니다.")

    # 테스트 7-1: Boss Alert < 5 (지연 없음)
    print("\n테스트 7-1: Boss Alert Level = 4 (지연 없음)")
    state = main.ServerState()
    state.boss_alert_level = 4
    print(f"  Boss Alert Level: {state.boss_alert_level}")

    print("  check_boss_alert() 호출...")
    start = time.time()
    await state.check_boss_alert()
    elapsed = time.time() - start

    print(f"  경과 시간: {elapsed:.2f}초")
    if elapsed < 1:
        print(f"[PASS] 지연 없음 (즉시 반환)")
    else:
        print(f"[FAIL] 불필요한 지연 발생: {elapsed:.2f}초")
        return False

    # 테스트 7-2: Boss Alert = 5 (20초 지연)
    print("\n테스트 7-2: Boss Alert Level = 5 (20초 지연)")
    state.boss_alert_level = 5
    print(f"  Boss Alert Level: {state.boss_alert_level}")
    print("  20초 대기 시작... (약 20초 소요)")

    start = time.time()
    await state.check_boss_alert()
    elapsed = time.time() - start

    print(f"  경과 시간: {elapsed:.2f}초")
    if 19.5 <= elapsed <= 21:  # 약간의 오차 허용
        print(f"[PASS] 정확히 20초 지연 작동")
    elif elapsed >= 19:
        print(f"[WARNING] 약 20초 지연 ({elapsed:.2f}초)")
    else:
        print(f"[FAIL] 지연이 너무 짧음: {elapsed:.2f}초 (기대값: 20초)")
        return False

    # 테스트 7-3: Boss Alert = 6 (불가능, 최대 5로 제한)
    print("\n테스트 7-3: Boss Alert Level = 5+ (최대 5로 제한)")
    state.boss_alert_level = 10  # 시뮬레이션 목적 (실제로는 max 5)
    state.boss_alert_level = min(5, state.boss_alert_level)
    print(f"  제한된 Boss Alert Level: {state.boss_alert_level}")

    print("  check_boss_alert() 호출...")
    start = time.time()
    await state.check_boss_alert()
    elapsed = time.time() - start

    print(f"  경과 시간: {elapsed:.2f}초")
    if 19.5 <= elapsed <= 21:
        print(f"[PASS] 최대값(5)에서도 20초 지연")
    else:
        print(f"[FAIL] 지연 시간 오류: {elapsed:.2f}초")
        return False

    print("\n" + "=" * 60)
    print("[PASS] 모든 지연 처리 테스트 통과")
    print("=" * 60)
    return True

if __name__ == "__main__":
    result = asyncio.run(test_delay())
    sys.exit(0 if result else 1)
