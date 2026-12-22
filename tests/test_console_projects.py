"""Play through the console projects with scripted input to make sure they still run.

These projects only use the standard library and don't need a network, window or microphone.
"""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

CASES = [
    ("Acronym Generator/acronym.py", "Portable Network Graphics!\n", ["PNG"]),
    ("Acronym Generator/acronym.py", "state-of-the-art\n", ["SOTA"]),
    ("ATM Machine/ATM machine.py", "1\n2\nabc\n1000\n2\n1\n3\n250.5\n4\n",
     ["1000.00", "Your new balance is 0.00", "Insufficient balance", "valid number", "Your new balance is 250.50"]),
    ("BMI Calculator/bmi_calculator.py", "170\n67\n", ["23.18", "Healthy"]),
    ("Chatty Bot/chatty bot.py", "z\nb\nc\nd\na\nKishan\n",
     ["did not understand", "that's a medium almond latte", "Thanks, Kishan!"]),
    ("Dice Simulator/Dice_Simulator.py", "y\nn\n", ["---------"]),
    ("Email Slicer/Email_Slicer.py", "bad\nname@gmail.com\n", ["username is name and your domain name is gmail.com"]),
    ("Password Generator/Password Generator.py", "2\n12\n", ["here is your Password"]),
    ("Random Number Guessing Game/random_no_guessing_game.py", "".join(f"{n}\n" for n in range(1, 101)),
     ["Congratulations", "Kudos"]),
    ("Rock Paper Scissor Game/main.py", "x\nr\n", ["Please type r, p or s", "You Choosed r"]),
    ("Rock Paper Scissor Game/rock_paper_scissor_game.py", "foo\nscissors\nend\n",
     ["Invalid choice", "The final scores are"]),
    ("Story Generator/Story_Generator.py", "", [" that lived in "]),
    ("Tic-Tac-Toe-Game/Tic-Tac-Toe-Game.py", "0\n7\n7\n4\n8\n5\n9\nn\n", ["1 to 9", "already filled", "X won"]),
    ("Tic-Tac-Toe-Game/Tic-Tac-Toe-Game.py", "5\n7\n9\n1\n4\n6\n3\n2\n8\nn\n", ["It's a Tie!!"]),
]


@pytest.mark.parametrize("script, stdin, expected", CASES, ids=[f"{c[0]}-{i}" for i, c in enumerate(CASES)])
def test_console_project(script, stdin, expected, tmp_path):
    result = subprocess.run([sys.executable, str(ROOT / script)], input=stdin, capture_output=True, text=True,
                            encoding="utf-8", cwd=tmp_path, timeout=60)
    output = result.stdout + result.stderr
    assert result.returncode == 0, output
    for text in expected:
        assert text in output, f"{text!r} not found in output:\n{output}"


def test_password_generator_uses_requested_length(tmp_path):
    result = subprocess.run([sys.executable, str(ROOT / "Password Generator/Password Generator.py")],
                            input="3\n20\n", capture_output=True, text=True, cwd=tmp_path, timeout=60)
    passwords = result.stdout.split("here is your Password")[1].split()
    assert len(passwords) == 3 and all(len(p) == 20 for p in passwords)
