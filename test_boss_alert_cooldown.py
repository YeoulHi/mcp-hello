"""
Boss Alert 자동 감소 (Cooldown) 테스트
Test 6: --boss_alertness_cooldown 파라미터에 따른 자동 감소 검증
"""

import sys
import time
sys.path.insert(0, '.')
import main

def test_boss_alert_cooldown():
    print("=" * 60)
    print("Test 6: Boss Alert 자동 감소")
    print("=" * 60)

    # 테스트 6-1: 10초 쿨다운
    print("\n테스트 6-1: --boss_alertness_cooldown 10")
    state = main.ServerState(boss_alertness_cooldown=10)
    state.boss_alert_level = 5
    print(f"  초기 Boss Alert: {state.boss_alert_level}")

    # 11초 경과 시뮬레이션
    state.last_boss_cooldown_time = time.time() - 11
    print("  11초 경과 후 update_boss_alert_cooldown() 호출...")
    state.update_boss_alert_cooldown()

    print(f"  업데이트 후 Boss Alert: {state.boss_alert_level}")
    try:
        assert state.boss_alert_level < 5, "감소하지 않음"
        decrease = 5 - state.boss_alert_level
        print(f"[PASS] 10초 쿨다운으로 {decrease}포인트 감소")
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return False

    # 테스트 6-2: 여러 번 감소
    print("\n테스트 6-2: 여러 쿨다운 주기 경과")
    state = main.ServerState(boss_alertness_cooldown=10)
    state.boss_alert_level = 5
    initial = state.boss_alert_level
    print(f"  초기 Boss Alert: {initial}")

    # 35초 경과 (3번 감소 가능)
    state.last_boss_cooldown_time = time.time() - 35
    print("  35초 경과 후 update_boss_alert_cooldown() 호출...")
    state.update_boss_alert_cooldown()

    print(f"  업데이트 후 Boss Alert: {state.boss_alert_level}")
    try:
        assert state.boss_alert_level < initial, "여러 번 감소하지 않음"
        decreases = initial - state.boss_alert_level
        print(f"[PASS] 여러 쿨다운 주기에 따른 {decreases}포인트 누적 감소")
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return False

    # 테스트 6-3: 최소값 제한
    print("\n테스트 6-3: 최소값(0) 제한")
    state = main.ServerState(boss_alertness_cooldown=10)
    state.boss_alert_level = 1
    print(f"  초기 Boss Alert: {state.boss_alert_level}")

    # 100초 경과 (충분히 많은 감소)
    state.last_boss_cooldown_time = time.time() - 100
    print("  100초 경과 후 update_boss_alert_cooldown() 호출...")
    state.update_boss_alert_cooldown()

    print(f"  업데이트 후 Boss Alert: {state.boss_alert_level}")
    try:
        assert state.boss_alert_level == 0, "최소값이 0이 아님"
        print(f"[PASS] Boss Alert 최소값 0 제한")
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return False

    # 테스트 6-4: 쿨다운 미만 경과 (변화 없음)
    print("\n테스트 6-4: 쿨다운 미만 경과 (변화 없음)")
    state = main.ServerState(boss_alertness_cooldown=10)
    state.boss_alert_level = 5
    initial = state.boss_alert_level
    print(f"  초기 Boss Alert: {initial}")

    # 5초 경과 (쿨다운 미만)
    state.last_boss_cooldown_time = time.time() - 5
    print("  5초 경과 후 update_boss_alert_cooldown() 호출...")
    state.update_boss_alert_cooldown()

    print(f"  업데이트 후 Boss Alert: {state.boss_alert_level}")
    try:
        assert state.boss_alert_level == initial, "쿨다운 미만 경과시 변화가 있으면 안 됨"
        print(f"[PASS] 쿨다운 미만 경과 시 변화 없음")
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return False

    print("\n" + "=" * 60)
    print("[PASS] 모든 Boss Alert 감소 테스트 통과")
    print("=" * 60)
    return True

if __name__ == "__main__":
    success = test_boss_alert_cooldown()
    sys.exit(0 if success else 1)
