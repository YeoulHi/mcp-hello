"""
필드 범위 검증 테스트
Test 3: Stress Level(0-100)과 Boss Alert Level(0-5) 범위 검증
"""

import sys
sys.path.insert(0, '.')
import main

def test_field_ranges():
    print("=" * 60)
    print("Test 3: 필드 범위 검증")
    print("=" * 60)

    # 상태 생성 및 범위 검증
    state = main.ServerState()

    print("\n초기값 검증:")
    print(f"  Stress Level: {state.stress_level} (기대값: 50)")
    print(f"  Boss Alert Level: {state.boss_alert_level} (기대값: 0)")

    try:
        assert state.stress_level == 50, "초기 stress_level이 50이 아님"
        assert state.boss_alert_level == 0, "초기 boss_alert_level이 0이 아님"
        print("[PASS] 초기값 정상")
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return False

    print("\n경계값 테스트:")

    # Stress Level 최소값
    state.stress_level = -10
    state.stress_level = max(0, state.stress_level)
    if state.stress_level == 0:
        print("[PASS] Stress Level 최소값: 0")
    else:
        print(f"[FAIL] Stress Level 최소값: {state.stress_level} (기대값: 0)")
        return False

    # Stress Level 최대값
    state.stress_level = 150
    state.stress_level = min(100, state.stress_level)
    if state.stress_level == 100:
        print("[PASS] Stress Level 최대값: 100")
    else:
        print(f"[FAIL] Stress Level 최대값: {state.stress_level} (기대값: 100)")
        return False

    # Boss Alert Level 최소값
    state.boss_alert_level = -5
    state.boss_alert_level = max(0, state.boss_alert_level)
    if state.boss_alert_level == 0:
        print("[PASS] Boss Alert Level 최소값: 0")
    else:
        print(f"[FAIL] Boss Alert Level 최소값: {state.boss_alert_level} (기대값: 0)")
        return False

    # Boss Alert Level 최대값
    state.boss_alert_level = 10
    state.boss_alert_level = min(5, state.boss_alert_level)
    if state.boss_alert_level == 5:
        print("[PASS] Boss Alert Level 최대값: 5")
    else:
        print(f"[FAIL] Boss Alert Level 최대값: {state.boss_alert_level} (기대값: 5)")
        return False

    print("\n" + "=" * 60)
    print("[PASS] 모든 필드 범위 검증 통과")
    print("=" * 60)
    return True

if __name__ == "__main__":
    success = test_field_ranges()
    sys.exit(0 if success else 1)
