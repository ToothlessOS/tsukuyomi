from mailbox import FormatError

import anthropic
import os
from dotenv import load_dotenv
import re
import subprocess

from core.prompt import build_prompt

load_dotenv()

client = anthropic.Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY"),
)

system_prompt = build_prompt()


def query_lm(messages):
    response = client.messages.create(
        model="MiniMax-M2.7",
        max_tokens=8192,
        system=system_prompt,
        messages=messages,
    )

    return response.content[1]


def parse_action(lm_output: str) -> str:
    """Take LM output, return action"""
    match = re.search(r"```bash-action\s*\n(.*?)\n?```", lm_output, re.DOTALL)
    return match.group(1).strip() if match else ""


def execute_action(command: str) -> str:
    """Execute action, return output"""

    result = subprocess.run(
        command,
        shell=True,
        text=True,
        env=os.environ,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=30,
    )

    return result.stdout


def auto_mode(messages: list, max_rounds=25) -> list:
    """Allow the agent to run autonomously until it decides to exit, without user input after each step."""
    auto_modes_messages = messages.copy()
    for i in range(max_rounds):
        print(f"--- Auto Mode Round {i+1} ---")
        lm_output = query_lm(auto_modes_messages).text
        print("Yachiyo (Auto) > \n", lm_output)
        auto_modes_messages.append({"role": "assistant", "content": lm_output})

        action = parse_action(lm_output)
        if action == "":
            continue
        print("Action (Auto) > \n", action)
        if action == "exit":
            print("Exiting auto mode...")
            break

        output = execute_action(action)
        print("Output (Auto) > \n", output)
        auto_modes_messages.append({"role": "user", "content": output})

    return auto_modes_messages


messages = []

print("Launching Tsukuyomi (v.0.0.1)... \n")

while True:
    try:
        # User input
        user_input = str(input("> "))
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting...")
            break
        messages.append({"role": "user", "content": user_input})

        # Query LM
        lm_output = query_lm(messages).text
        print("Yachiyo > \n", lm_output)
        # Add to context
        messages.append({"role": "assistant", "content": lm_output})

        # Parse action
        action = parse_action(lm_output)  # separate the action from output
        print(
            "DEBUG > Parsed action:", repr(action)
        )  # debug print to check the parsed action
        if action == "":
            continue  # no action, skip execution
        if action == "auto":
            print("Entering auto mode...")
            messages = auto_mode(
                messages
            )  # run auto mode and update messages with the full conversation
            continue  # after auto mode finishes, go back to user input
        print("Action > \n", action)
        if action == "exit":
            break

        output = execute_action(action)
        print("Output > \n", output)
        messages.append({"role": "user", "content": output})  # send command output back
    except Exception as e:
        print(f"Error > {e}")
        messages.append({"role": "user", "content": f"Error: {e}"})
