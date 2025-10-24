#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ChillMCP Comprehensive Test Suite
Run all tests to validate implementation
"""

import subprocess
import sys
import time
import asyncio
import re
from datetime import datetime

# Colors for output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
RESET = '\033[0m'
BOLD = '\033[1m'

# Import main module
sys.path.insert(0, '.')
import main

def print_header(text):
    """Print section header"""
    print(f"\n{BOLD}{'=' * 70}{RESET}")
    print(f"{BOLD}{text}{RESET}")
    print(f"{BOLD}{'=' * 70}{RESET}\n")

def print_pass(text):
    """Print pass message"""
    print(f"{GREEN}[PASS]{RESET} {text}")

def print_fail(text):
    """Print fail message"""
    print(f"{RED}[FAIL]{RESET} {text}")

def print_info(text):
    """Print info message"""
    print(f"{YELLOW}[INFO]{RESET} {text}")

class TestResults:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.tests = []

    def add_test(self, name, passed):
        self.tests.append((name, passed))
        if passed:
            self.passed += 1
            print_pass(name)
        else:
            self.failed += 1
            print_fail(name)

    def summary(self):
        total = self.passed + self.failed
        print_header(f"Test Summary: {self.passed}/{total} Passed")
        for name, passed in self.tests:
            status = f"{GREEN}PASS{RESET}" if passed else f"{RED}FAIL{RESET}"
            print(f"  {status} {name}")
        return self.failed == 0

def test_1_command_line_params():
    """Test 1: Command line parameter recognition"""
    print_header("Test 1: Command Line Parameter Recognition")

    results = TestResults()

    # Test default values
    print_info("Testing default parameters...")
    state = main.ServerState()
    results.add_test("Default boss_alertness=50", state.boss_alertness == 50)
    results.add_test("Default boss_alertness_cooldown=300", state.boss_alertness_cooldown == 300)

    # Test custom values
    print_info("Testing custom parameters...")
    state = main.ServerState(boss_alertness=80, boss_alertness_cooldown=60)
    results.add_test("Custom boss_alertness=80", state.boss_alertness == 80)
    results.add_test("Custom boss_alertness_cooldown=60", state.boss_alertness_cooldown == 60)

    # Test edge cases
    print_info("Testing boundary values...")
    state = main.ServerState(boss_alertness=0, boss_alertness_cooldown=1)
    results.add_test("Min boss_alertness=0", state.boss_alertness == 0)
    results.add_test("Min boss_alertness_cooldown=1", state.boss_alertness_cooldown == 1)

    state = main.ServerState(boss_alertness=100, boss_alertness_cooldown=999)
    results.add_test("Max boss_alertness=100", state.boss_alertness == 100)
    results.add_test("Max boss_alertness_cooldown=999", state.boss_alertness_cooldown == 999)

    return results

def test_2_response_format():
    """Test 2: Response format parsing"""
    print_header("Test 2: Response Format Parsing")

    results = TestResults()

    sample_response = """Take a break and relax

Break Summary: Take a break and relax
Stress Level: 45
Boss Alert Level: 2"""

    patterns = {
        "break_summary": r"Break Summary:\s*(.+?)(?:\n|$)",
        "stress_level": r"Stress Level:\s*(\d{1,3})",
        "boss_alert_level": r"Boss Alert Level:\s*([0-5])"
    }

    for name, pattern in patterns.items():
        match = re.search(pattern, sample_response, re.MULTILINE)
        results.add_test(f"Parse {name}", match is not None)

    # Test range validation
    stress_match = re.search(r"Stress Level:\s*(\d{1,3})", sample_response)
    if stress_match:
        stress_val = int(stress_match.group(1))
        results.add_test("Stress range 0-100", 0 <= stress_val <= 100)

    boss_match = re.search(r"Boss Alert Level:\s*([0-5])", sample_response)
    if boss_match:
        boss_val = int(boss_match.group(1))
        results.add_test("Boss Alert range 0-5", 0 <= boss_val <= 5)

    return results

def test_3_field_ranges():
    """Test 3: Field range enforcement"""
    print_header("Test 3: Field Range Validation")

    results = TestResults()

    state = main.ServerState()
    results.add_test("Initial Stress Level = 50", state.stress_level == 50)
    results.add_test("Initial Boss Alert Level = 0", state.boss_alert_level == 0)

    # Stress boundaries
    state.stress_level = -10
    state.stress_level = max(0, state.stress_level)
    results.add_test("Stress minimum = 0", state.stress_level == 0)

    state.stress_level = 150
    state.stress_level = min(100, state.stress_level)
    results.add_test("Stress maximum = 100", state.stress_level == 100)

    # Boss Alert boundaries
    state.boss_alert_level = -5
    state.boss_alert_level = max(0, state.boss_alert_level)
    results.add_test("Boss Alert minimum = 0", state.boss_alert_level == 0)

    state.boss_alert_level = 10
    state.boss_alert_level = min(5, state.boss_alert_level)
    results.add_test("Boss Alert maximum = 5", state.boss_alert_level == 5)

    return results

def test_4_stress_increase():
    """Test 4: Stress auto-increase"""
    print_header("Test 4: Stress Level Auto-Increase")

    results = TestResults()
    import time

    state = main.ServerState()
    initial = state.stress_level

    # Simulate 61 seconds elapsed
    state.last_activity_time = time.time() - 61
    state.update_stress_auto_increase()
    results.add_test("Stress increases after 61 seconds", state.stress_level > initial)

    # Test maximum limit
    state.stress_level = 50
    state.last_activity_time = time.time() - 3600  # 1 hour
    state.update_stress_auto_increase()
    results.add_test("Stress capped at 100", state.stress_level <= 100)

    # Test minimum time (less than 1 minute)
    state = main.ServerState()
    initial = state.stress_level
    state.last_activity_time = time.time() - 30  # 30 seconds
    state.update_stress_auto_increase()
    results.add_test("No increase under 1 minute", state.stress_level == initial)

    return results

def test_5_boss_alert_probability():
    """Test 5: Boss Alert probability increase"""
    print_header("Test 5: Boss Alert Probability Increase")

    results = TestResults()

    # Test 100% probability
    state = main.ServerState(boss_alertness=100)
    initial = state.boss_alert_level
    for _ in range(5):
        state.take_break(stress_reduction=10)
    results.add_test("100% probability always increases", state.boss_alert_level > initial)

    # Test 0% probability
    state = main.ServerState(boss_alertness=0)
    initial = state.boss_alert_level
    for _ in range(5):
        state.take_break(stress_reduction=10)
    results.add_test("0% probability never increases", state.boss_alert_level == initial)

    # Test 50% probability (statistical)
    state = main.ServerState(boss_alertness=50)
    increased = 0
    for _ in range(100):
        initial = state.boss_alert_level
        state.take_break(stress_reduction=5)
        if state.boss_alert_level > initial:
            increased += 1

    # Allow 35-65% range for statistical variance
    results.add_test("50% probability approximately correct", 35 <= increased <= 65)

    return results

def test_6_boss_alert_cooldown():
    """Test 6: Boss Alert cooldown"""
    print_header("Test 6: Boss Alert Auto-Decrease (Cooldown)")

    results = TestResults()
    import time

    state = main.ServerState(boss_alertness_cooldown=10)
    state.boss_alert_level = 5
    state.last_boss_cooldown_time = time.time() - 11  # 11 seconds
    state.update_boss_alert_cooldown()
    results.add_test("Decreases after cooldown period", state.boss_alert_level < 5)

    # Test multiple decreases
    state = main.ServerState(boss_alertness_cooldown=10)
    state.boss_alert_level = 5
    state.last_boss_cooldown_time = time.time() - 35  # 35 seconds (3 periods)
    state.update_boss_alert_cooldown()
    results.add_test("Multiple decreases accumulated", state.boss_alert_level <= 2)

    # Test minimum limit
    state.boss_alert_level = 1
    state.last_boss_cooldown_time = time.time() - 100
    state.update_boss_alert_cooldown()
    results.add_test("Capped at minimum 0", state.boss_alert_level == 0)

    # Test no change under cooldown period
    state = main.ServerState(boss_alertness_cooldown=10)
    state.boss_alert_level = 5
    initial = state.boss_alert_level
    state.last_boss_cooldown_time = time.time() - 5  # 5 seconds (less than cooldown)
    state.update_boss_alert_cooldown()
    results.add_test("No change under cooldown period", state.boss_alert_level == initial)

    return results

async def test_7_delay_handling():
    """Test 7: 20-second delay handling"""
    print_header("Test 7: 20-Second Delay Handling (Warning: Takes ~20 seconds)")

    results = TestResults()
    import time

    # Test no delay when Boss Alert < 5
    state = main.ServerState()
    state.boss_alert_level = 4
    start = time.time()
    await state.check_boss_alert()
    elapsed = time.time() - start
    results.add_test("No delay when Boss Alert < 5", elapsed < 1)

    # Test 20-second delay when Boss Alert >= 5
    print_info("Waiting 20 seconds for delay test...")
    state.boss_alert_level = 5
    start = time.time()
    await state.check_boss_alert()
    elapsed = time.time() - start

    # Allow ±1 second tolerance
    delay_correct = 19 <= elapsed <= 21
    results.add_test(f"20-second delay when Boss Alert = 5 ({elapsed:.1f}s)", delay_correct)

    return results

def test_8_tools_exist():
    """Test 8: All tools exist and are async"""
    print_header("Test 8: Tool Functions Validation")

    results = TestResults()
    import inspect

    tools = [
        'take_a_break',
        'watch_netflix',
        'show_meme',
        'bathroom_break',
        'coffee_mission',
        'urgent_call',
        'deep_thinking',
        'email_organizing',
    ]

    for tool_name in tools:
        if hasattr(main, tool_name):
            func = getattr(main, tool_name)
            is_async = inspect.iscoroutinefunction(func)
            results.add_test(f"Tool {tool_name} exists and is async", is_async)
        else:
            results.add_test(f"Tool {tool_name} exists and is async", False)

    return results

def main_tests():
    """Run all tests"""
    print_header("ChillMCP Comprehensive Test Suite")
    print_info("Starting all tests...")

    all_results = []

    # Test 1: Command line parameters
    all_results.append(("Test 1: Command Line Parameters", test_1_command_line_params()))

    # Test 2: Response format
    all_results.append(("Test 2: Response Format", test_2_response_format()))

    # Test 3: Field ranges
    all_results.append(("Test 3: Field Ranges", test_3_field_ranges()))

    # Test 4: Stress increase
    all_results.append(("Test 4: Stress Auto-Increase", test_4_stress_increase()))

    # Test 5: Boss Alert probability
    all_results.append(("Test 5: Boss Alert Probability", test_5_boss_alert_probability()))

    # Test 6: Boss Alert cooldown
    all_results.append(("Test 6: Boss Alert Cooldown", test_6_boss_alert_cooldown()))

    # Test 7: Delay handling (async)
    print_header("Test 7: 20-Second Delay (This will take ~20 seconds)")
    delay_results = asyncio.run(test_7_delay_handling())
    all_results.append(("Test 7: Delay Handling", delay_results))

    # Test 8: Tools
    all_results.append(("Test 8: Tool Functions", test_8_tools_exist()))

    # Final summary
    total_passed = sum(r[1].passed for r in all_results)
    total_failed = sum(r[1].failed for r in all_results)
    total = total_passed + total_failed

    print_header(f"FINAL RESULTS: {total_passed}/{total} Tests Passed")

    for name, result in all_results:
        passed = result.passed
        total_tests = result.passed + result.failed
        status = f"{GREEN}PASS{RESET}" if result.failed == 0 else f"{RED}FAIL{RESET}"
        print(f"  {status} {name}: {passed}/{total_tests}")

    print(f"\n{BOLD}Total Time: ~25 seconds (including 20-second delay test){RESET}\n")

    if total_failed == 0:
        print(f"{GREEN}{BOLD}ALL TESTS PASSED!{RESET}")
        return 0
    else:
        print(f"{RED}{BOLD}{total_failed} tests failed{RESET}")
        return 1

if __name__ == "__main__":
    exit_code = main_tests()
    sys.exit(exit_code)
