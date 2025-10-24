#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Response format parsing validation test
Test 2: Verify response contains required fields and is parseable
"""

import re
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

if __name__ == "__main__":
    print("=" * 60)
    print("Test 2: Response Format Parsing")
    print("=" * 60)

    # 테스트 샘플 응답
    sample_response = """Take a break and relax

Break Summary: Take a break and relax
Stress Level: 45
Boss Alert Level: 2"""

    print("\n테스트 응답:")
    print("-" * 60)
    print(sample_response)
    print("-" * 60)

    result = validate_response(sample_response)

    print("\nParsing Results:")
    for key, value in result["parsed"].items():
        print(f"  {key}: {value}")

    print("\nValidation Result:")
    if result["valid"]:
        print("[PASS] Response format is valid")
    else:
        print("[FAIL] Response format has errors:")
        for error in result["errors"]:
            print(f"  - {error}")

    print("=" * 60)
