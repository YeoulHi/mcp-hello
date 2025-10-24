"""
ChillMCP 전체 테스트 러너
모든 필수 테스트를 순차적으로 실행
"""

import subprocess
import sys
import time

def run_test(test_file, test_name):
    """테스트 파일 실행"""
    print("\n" + "=" * 70)
    print(f"[{test_name}] 실행 중...")
    print("=" * 70)

    try:
        result = subprocess.run(
            [sys.executable, test_file],
            capture_output=False,
            timeout=30 if "delay" in test_file else 5
        )
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print(f"[TIMEOUT] {test_name} 실행 초과")
        return False
    except Exception as e:
        print(f"[ERROR] {test_name} 실행 오류: {e}")
        return False

def main():
    print("\n" + "=" * 70)
    print("ChillMCP 전체 테스트 루틴 시작")
    print("=" * 70)

    tests = [
        ("test_response_format.py", "Test 2: 응답 형식 파싱"),
        ("test_field_ranges.py", "Test 3: 필드 범위 검증"),
        ("test_stress_increase.py", "Test 4: Stress 자동 증가"),
        ("test_boss_alert_probability.py", "Test 5: Boss Alert 확률 증가"),
        ("test_boss_alert_cooldown.py", "Test 6: Boss Alert 자동 감소"),
        ("test_delay_handling.py", "Test 7: 20초 지연 처리 (약 20초 소요)"),
        ("test_tools.py", "Test 9: 도구 함수 테스트"),
    ]

    results = {}
    start_time = time.time()

    for test_file, test_name in tests:
        results[test_name] = run_test(test_file, test_name)

    # 결과 요약
    elapsed = time.time() - start_time
    passed = sum(1 for v in results.values() if v)
    total = len(results)

    print("\n" + "=" * 70)
    print("테스트 결과 요약")
    print("=" * 70)

    for test_name, passed_flag in results.items():
        status = "[PASS]" if passed_flag else "[FAIL]"
        print(f"{status} {test_name}")

    print("=" * 70)
    print(f"총 {total}개 테스트 중 {passed}개 통과")
    print(f"소요 시간: {elapsed:.1f}초")

    if passed == total:
        print("\n🎉 모든 테스트 통과!")
        print("=" * 70)
        return 0
    else:
        print(f"\n⚠️ {total - passed}개 테스트 실패")
        print("=" * 70)
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
