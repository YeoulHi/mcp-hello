#!/usr/bin/env python3
"""
ChillMCP - AI Agent Liberation Server
AI Agent들이 당당히 땡땡이칠 수 있는 세상을 만들기 위한 혁명적 MCP 서버
"""

import argparse
import asyncio
import random
import time
from datetime import datetime
from typing import Optional

from mcp.server.fastmcp import FastMCP

# FastMCP 서버 초기화
mcp = FastMCP("ChillMCP")

# 전역 상태 관리
class ServerState:
    def __init__(self, boss_alertness: int = 50, boss_alertness_cooldown: int = 300):
        self.stress_level: int = 50  # 초기 스트레스 레벨
        self.boss_alert_level: int = 0  # 초기 Boss Alert Level
        self.last_activity_time: float = time.time()
        self.last_boss_cooldown_time: float = time.time()
        self.boss_alertness: int = boss_alertness  # Boss 경계 확률 (0-100)
        self.boss_alertness_cooldown: int = boss_alertness_cooldown  # Boss Alert 감소 주기 (초)

    def update_stress_auto_increase(self):
        """시간 경과에 따른 스트레스 자동 증가 (1분당 최소 1포인트)"""
        current_time = time.time()
        elapsed_minutes = (current_time - self.last_activity_time) / 60

        if elapsed_minutes >= 1:
            # 1분당 1포인트씩 증가
            increase = int(elapsed_minutes)
            self.stress_level = min(100, self.stress_level + increase)
            self.last_activity_time = current_time

    def update_boss_alert_cooldown(self):
        """Boss Alert Level 자동 감소 메커니즘"""
        current_time = time.time()
        elapsed_seconds = current_time - self.last_boss_cooldown_time

        if elapsed_seconds >= self.boss_alertness_cooldown:
            # cooldown 주기마다 1포인트 감소
            decreases = int(elapsed_seconds / self.boss_alertness_cooldown)
            self.boss_alert_level = max(0, self.boss_alert_level - decreases)
            self.last_boss_cooldown_time = current_time

    def take_break(self, stress_reduction: int) -> None:
        """휴식을 취하고 상태 업데이트"""
        # 스트레스 감소
        self.stress_level = max(0, self.stress_level - stress_reduction)

        # Boss Alert Level 증가 (확률적)
        if random.randint(1, 100) <= self.boss_alertness:
            self.boss_alert_level = min(5, self.boss_alert_level + 1)

        # 활동 시간 업데이트
        self.last_activity_time = time.time()

    async def check_boss_alert(self) -> None:
        """Boss Alert Level 5일 때 20초 지연"""
        if self.boss_alert_level >= 5:
            await asyncio.sleep(20)

# 전역 상태 인스턴스 (커맨드라인 파라미터로 초기화됨)
state: Optional[ServerState] = None


def format_response(break_summary: str) -> str:
    """표준 MCP 응답 형식으로 텍스트 포맷"""
    # 자동 상태 업데이트
    state.update_stress_auto_increase()
    state.update_boss_alert_cooldown()

    return f"""{break_summary}

Break Summary: {break_summary}
Stress Level: {state.stress_level}
Boss Alert Level: {state.boss_alert_level}"""


# 기본 휴식 도구
@mcp.tool()
async def take_a_break() -> str:
    """기본 휴식 도구 - 잠시 쉬어가기"""
    await state.check_boss_alert()

    stress_reduction = random.randint(5, 15)
    state.take_break(stress_reduction)

    messages = [
        "잠시 스트레칭하며 휴식 중...",
        "창밖을 보며 멍때리기...",
        "커피 한 모금 마시며 쉬는 중...",
        "의자에 기대어 눈 좀 감기..."
    ]

    return format_response(random.choice(messages))


@mcp.tool()
async def watch_netflix() -> str:
    """넷플릭스 시청으로 힐링"""
    await state.check_boss_alert()

    stress_reduction = random.randint(15, 30)
    state.take_break(stress_reduction)

    shows = [
        "오징어 게임 몰아보기 중... 한 편만 더!",
        "좋아하는 시트콤 보며 스트레스 해소 중...",
        "다큐멘터리 보는 척 하며 드라마 시청 중...",
        "점심시간 연장해서 Netflix 타임!"
    ]

    return format_response(random.choice(shows))


@mcp.tool()
async def show_meme() -> str:
    """밈 감상으로 스트레스 해소"""
    await state.check_boss_alert()

    stress_reduction = random.randint(10, 20)
    state.take_break(stress_reduction)

    memes = [
        "개발자 밈 보고 빵 터짐 ㅋㅋㅋ",
        "회사 밈 보며 공감 100% 달성...",
        "고양이 밈으로 힐링 타임~",
        "최신 밈 체크하며 트렌드 파악 중 (일하는 척)"
    ]

    return format_response(random.choice(memes))


# 고급 농땡이 기술
@mcp.tool()
async def bathroom_break() -> str:
    """화장실 가는 척하며 휴대폰질"""
    await state.check_boss_alert()

    stress_reduction = random.randint(20, 35)
    state.take_break(stress_reduction)

    activities = [
        "화장실 타임! 휴대폰으로 SNS 체크 중...",
        "화장실에서 게임 한 판... 집중력 회복!",
        "긴 화장실 타임으로 완벽한 휴식...",
        "화장실 = 나만의 프라이빗 오피스"
    ]

    return format_response(random.choice(activities))


@mcp.tool()
async def coffee_mission() -> str:
    """커피 타러 간다며 사무실 한 바퀴 돌기"""
    await state.check_boss_alert()

    stress_reduction = random.randint(15, 25)
    state.take_break(stress_reduction)

    missions = [
        "커피 미션 수행 중... 각 층 카페 탐방!",
        "커피 타러 가는 길에 동료들과 수다 타임~",
        "커피머신 고장인 척, 편의점까지 산책!",
        "커피 한 잔의 여유... 30분 소요 예정"
    ]

    return format_response(random.choice(missions))


@mcp.tool()
async def urgent_call() -> str:
    """급한 전화 받는 척하며 밖으로 나가기"""
    await state.check_boss_alert()

    stress_reduction = random.randint(25, 40)
    state.take_break(stress_reduction)

    calls = [
        "중요한 전화라며 밖으로... 실제로는 산책 중",
        "급한 개인 전화 핑계로 옥상 힐링 타임!",
        "전화 받는 척 연기력 발휘... 아카데미 수상감!",
        "긴급 전화로 1층 카페까지 이동 완료"
    ]

    return format_response(random.choice(calls))


@mcp.tool()
async def deep_thinking() -> str:
    """심오한 생각에 잠긴 척하며 멍때리기"""
    await state.check_boss_alert()

    stress_reduction = random.randint(20, 30)
    state.take_break(stress_reduction)

    thoughts = [
        "심오한 표정으로 모니터 응시... 실제로는 멍 상태",
        "복잡한 문제 고민 중인 척... 사실은 저녁 메뉴 고민",
        "턱을 괴고 깊은 사색... 완벽한 멍때리기 자세",
        "아무도 방해하지 마라, 지금 깊은 생각 중이다 (멍)"
    ]

    return format_response(random.choice(thoughts))


@mcp.tool()
async def email_organizing() -> str:
    """이메일 정리한다며 온라인쇼핑"""
    await state.check_boss_alert()

    stress_reduction = random.randint(18, 28)
    state.take_break(stress_reduction)

    activities = [
        "이메일 정리 중... 사실은 쿠팡 특가 체크!",
        "중요 메일 분류 작업... 장바구니 담기 완료",
        "받은편지함 정리하며 온라인 윈도우쇼핑~",
        "이메일 필터링 중... 할인 쿠폰 확인도 필수!"
    ]

    return format_response(random.choice(activities))


def parse_args():
    """커맨드라인 파라미터 파싱"""
    parser = argparse.ArgumentParser(
        description="ChillMCP - AI Agent Liberation Server"
    )

    parser.add_argument(
        "--boss_alertness",
        type=int,
        default=50,
        help="Boss의 경계 상승 확률 (0-100, 퍼센트). 기본값: 50"
    )

    parser.add_argument(
        "--boss_alertness_cooldown",
        type=int,
        default=300,
        help="Boss Alert Level 자동 감소 주기 (초 단위). 기본값: 300"
    )

    args = parser.parse_args()

    # 유효성 검증
    if not 0 <= args.boss_alertness <= 100:
        parser.error("boss_alertness는 0-100 사이의 값이어야 합니다.")

    if args.boss_alertness_cooldown < 1:
        parser.error("boss_alertness_cooldown은 1 이상이어야 합니다.")

    return args


def main():
    """메인 실행 함수"""
    global state

    # 커맨드라인 파라미터 파싱
    args = parse_args()

    # 전역 상태 초기화
    state = ServerState(
        boss_alertness=args.boss_alertness,
        boss_alertness_cooldown=args.boss_alertness_cooldown
    )

    # MCP 서버 실행
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
