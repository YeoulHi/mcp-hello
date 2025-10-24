"""
도구 함수 직접 테스트
Test 9: 모든 도구를 직접 호출하여 정상 작동 검증
"""

import sys
import asyncio
sys.path.insert(0, '.')
import main

async def test_all_tools():
    """모든 도구를 직접 호출하여 테스트"""

    print("=" * 60)
    print("Test 9: 도구 함수 직접 테스트")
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

    passed = 0
    failed = 0

    for tool_name, tool_func in tools:
        print(f"\n테스트: {tool_name}")

        # 서버 상태 초기화
        main.state = main.ServerState()

        try:
            # 도구 호출
            print(f"  도구 호출...")
            result = await tool_func()

            # 결과 확인
            print(f"  응답 길이: {len(result)} 글자")

            # 필수 필드 확인
            required_fields = ["Stress Level:", "Boss Alert Level:"]
            missing_fields = []

            for field in required_fields:
                if field not in result:
                    missing_fields.append(field)

            if missing_fields:
                print(f"  [FAIL] 필드 누락: {missing_fields}")
                failed += 1
            else:
                print(f"  [PASS] 모든 필드 포함")
                passed += 1

            # 응답 샘플 출력
            print(f"  응답 샘플:")
            for line in result.split("\n")[:3]:
                if line.strip():
                    print(f"    {line}")

        except Exception as e:
            print(f"  [FAIL] 오류: {e}")
            failed += 1

    print("\n" + "=" * 60)
    print(f"결과: {passed}/{len(tools)} 도구 통과")
    if failed == 0:
        print("[PASS] 모든 도구 테스트 통과")
    else:
        print(f"[FAIL] {failed}개 도구 실패")
    print("=" * 60)

    return failed == 0

if __name__ == "__main__":
    result = asyncio.run(test_all_tools())
    sys.exit(0 if result else 1)
