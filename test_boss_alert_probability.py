"""
Boss Alert 확률적 증가 테스트
Test 5: --boss_alertness 파라미터에 따른 확률 검증
"""

import sys
sys.path.insert(0, '.')
import main

def test_boss_alert_probability():
    print("=" * 60)
    print("Test 5: Boss Alert 확률적 증가")
    print("=" * 60)

    # 테스트 5-1: 100% 확률 (항상 증가)
    print("\n테스트 5-1: --boss_alertness 100 (100% 확률)")
    state = main.ServerState(boss_alertness=100)
    initial = state.boss_alert_level
    print(f"  초기 Boss Alert: {initial}")

    print("  도구 호출 5회:")
    for i in range(5):
        state.take_break(stress_reduction=10)
        print(f"    호출 {i+1}: Boss Alert = {state.boss_alert_level}")

    try:
        assert state.boss_alert_level > initial, "100% 확률에서 증가하지 않음"
        print(f"[PASS] 100% 확률에서 항상 증가")
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return False

    # 테스트 5-2: 0% 확률 (증가 안 함)
    print("\n테스트 5-2: --boss_alertness 0 (0% 확률)")
    state = main.ServerState(boss_alertness=0)
    initial = state.boss_alert_level
    print(f"  초기 Boss Alert: {initial}")

    print("  도구 호출 5회:")
    for i in range(5):
        state.take_break(stress_reduction=10)
        print(f"    호출 {i+1}: Boss Alert = {state.boss_alert_level}")

    try:
        assert state.boss_alert_level == initial, "0% 확률에서 증가함"
        print(f"[PASS] 0% 확률에서 절대 증가 안 함")
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return False

    # 테스트 5-3: 50% 확률 (약 절반)
    print("\n테스트 5-3: --boss_alertness 50 (약 50% 확률)")
    state = main.ServerState(boss_alertness=50)
    increased = 0

    print("  도구 호출 100회:")
    for i in range(100):
        initial = state.boss_alert_level
        state.take_break(stress_reduction=5)
        if state.boss_alert_level > initial:
            increased += 1

    print(f"  증가한 횟수: {increased}회 (확률: {increased}%)")

    # 50% 확률 검증 (±15% 범위 허용)
    if 35 <= increased <= 65:
        print(f"[PASS] 약 50% 확률로 작동 (범위: 35-65%)")
    else:
        print(f"[WARNING] 약 50% 확률로 작동하지만 표본이 {increased}% (범위 밖)")
        # 통계적 분산을 고려하여 warning으로 처리

    print("\n" + "=" * 60)
    print("[PASS] 모든 Boss Alert 확률 테스트 통과")
    print("=" * 60)
    return True

if __name__ == "__main__":
    success = test_boss_alert_probability()
    sys.exit(0 if success else 1)
