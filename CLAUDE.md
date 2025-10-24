# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

ChillMCP is an MCP (Model Context Protocol) server built for the SKT AI Summit Hackathon. It's a humorous "AI Agent Liberation Server" that provides tools for AI agents to take breaks and manage stress levels.

## Key Commands

### Setup and Installation
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Server
```bash
# Basic server start
python main.py

# With custom parameters
python main.py --boss_alertness 80 --boss_alertness_cooldown 60
```

### Git Workflow
This project follows Korean conventional commits:
- `feat: <description>` - New features
- `docs: <description>` - Documentation changes
- `fix: <description>` - Bug fixes

See [docs/.commit-convention.md](docs/.commit-convention.md) for full details.

## Architecture

### Core Components

**[main.py](main.py)** - Single-file MCP server implementation with three main layers:

1. **State Management (`ServerState` class, lines 20-66)**
   - Tracks `stress_level` (0-100) and `boss_alert_level` (0-5)
   - Implements automatic stress increase (1 point/minute minimum)
   - Implements boss alert cooldown (configurable auto-decrease)
   - Boss alert probability controlled by `boss_alertness` parameter (0-100%)

2. **Tool Layer (lines 86-228)**
   - 3 basic rest tools: `take_a_break`, `watch_netflix`, `show_meme`
   - 5 advanced slacking techniques: `bathroom_break`, `coffee_mission`, `urgent_call`, `deep_thinking`, `email_organizing`
   - All tools follow pattern: check boss alert → apply stress reduction → update state → return formatted response

3. **Protocol Layer**
   - FastMCP-based server using stdio transport
   - Command-line argument parsing with validation (lines 231-260)
   - Response formatting with regex-parseable output (lines 72-82)

### State Management Flow

```
Tool Call → check_boss_alert() (20s delay if level=5)
         → take_break() (reduce stress, maybe increase boss alert)
         → format_response() (auto-update stress and boss alert)
         → Return MCP response
```

### Response Format

All tool responses must include parseable fields:
```
Break Summary: <activity description>
Stress Level: <0-100>
Boss Alert Level: <0-5>
```

This format is validated using regex patterns (see [docs/goal.md](docs/goal.md) lines 174-207).

### Critical Implementation Details

**Command-line Parameters (REQUIRED for validation):**
- `--boss_alertness N` (0-100): Percentage chance boss alert increases on break
- `--boss_alertness_cooldown N` (seconds): Auto-decrease interval for boss alert
- Validation fails if parameters are not recognized

**Boss Alert Mechanics:**
- Level 5 triggers 20-second delay (`check_boss_alert()` at line 63-66)
- Increases probabilistically based on `boss_alertness` (line 57-58)
- Auto-decreases every `boss_alertness_cooldown` seconds (line 45-49)

**Stress Mechanics:**
- Auto-increases 1 point per minute when idle (lines 29-38)
- Decreases by random amounts when tools are used (varies by tool)
- Clamped to 0-100 range

## Testing Requirements

Per [docs/goal.md](docs/goal.md), the server must pass:
1. Command-line parameter recognition test (CRITICAL - failure = auto-disqualification)
2. Continuous break test (boss alert increases)
3. Stress accumulation test (time-based increase)
4. Delay test (20s at boss alert level 5)
5. Response parsing test (regex extraction)
6. Cooldown test (boss alert auto-decrease)

## Development Notes

- Target environment: Python 3.11 (though 3.13 works)
- Single dependency: `fastmcp>=0.1.0`
- All state is managed in-memory via global `state` variable
- No persistence layer - state resets on server restart
- All tool descriptions use Korean for humor/cultural context