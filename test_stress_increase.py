"""
Stress Level 자동 증가 테스트
Test 4: 시간 경과에 따른 Stress Level 자동 증가 검증
"""

import sys
import time
sys.path.insert(0, '.')
import main

def test_stress_increase():
    print("=" * 60)
    print("Test 4: Stress Level 자동 증가")
    print("=" * 60)

    state = main.ServerState()
    initial_stress = state.stress_level
    print(f"\n초기 Stress Level: {initial_stress}")

    # Test 4-1: 1분 경과 테스트
    print("\n테스트 4-1: 61초 경과")
    state.last_activity_time = time.time() - 61  # 61초 전
    print("  update_stress_auto_increase() 호출...")
    state.update_stress_auto_increase()

    print(f"  업데이트 후 Stress Level: {state.stress_level}")
    try:
        assert state.stress_level > initial_stress, "Stress가 증가하지 않음"
        increase = state.stress_level - initial_stress
        print(f"[PASS] Stress Level 증가: {increase}포인트")
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return False

    # Test 4-2: 극단적 시간 경과 테스트
    print("\n테스트 4-2: 1시간 경과 (극단적 상황)")
    state.last_activity_time = time.time() - 3600  # 1시간 전
    print("  update_stress_auto_increase() 호출...")
    state.update_stress_auto_increase()

    print(f"  업데이트 후 Stress Level: {state.stress_level}")
    try:
        assert state.stress_level <= 100, "Stress가 100을 초과"
        print(f"[PASS] Stress 최대값 제한 작동 (최대 100)")
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return False

    # Test 4-3: 1분 미만 경과 (변화 없음)
    print("\n테스트 4-3: 30초 경과 (1분 미만, 변화 없음)")
    state = main.ServerState()
    initial_stress = state.stress_level
    state.last_activity_time = time.time() - 30  # 30초 전
    state.update_stress_auto_increase()

    print(f"  업데이트 후 Stress Level: {state.stress_level}")
    try:
        assert state.stress_level == initial_stress, "1분 미만 경과시 변화가 있으면 안 됨"
        print(f"[PASS] 1분 미만 경과 시 변화 없음")
    except AssertionError as e:
        print(f"[FAIL] {e}")
        return False

    print("\n" + "=" * 60)
    print("[PASS] 모든 Stress 증가 테스트 통과")
    print("=" * 60)
    return True

if __name__ == "__main__":
    success = test_stress_increase()
    sys.exit(0 if success else 1)
