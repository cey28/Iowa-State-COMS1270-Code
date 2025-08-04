"""
rockPaperScissorsTests.py

Author: Ceylin Telli
Date: July 28, 2025
Lab #9

This file contains pytest unit tests for the Rock-Paper-Scissors game.
"""

import pytest
from rockPaperScissors import generateComputerMove, determineWinner, playRound


def test_generateComputerMove():
    for _ in range(10):
        move = generateComputerMove()
        assert move in ["Rock", "Paper", "Scissors"]


def test_determineWinner_player_wins():
    assert determineWinner("Rock", "Scissors") == "Rock"
    assert determineWinner("Paper", "Rock") == "Paper"
    assert determineWinner("Scissors", "Paper") == "Scissors"


def test_determineWinner_computer_wins():
    assert determineWinner("Scissors", "Rock") == "Rock"
    assert determineWinner("Rock", "Paper") == "Paper"
    assert determineWinner("Paper", "Scissors") == "Scissors"


def test_determineWinner_draw():
    assert determineWinner("Rock", "Rock") == "Draw"
    assert determineWinner("Paper", "Paper") == "Draw"
    assert determineWinner("Scissors", "Scissors") == "Draw"


def test_playRound_return_format():
    result = playRound("Rock")
    assert isinstance(result, str)
    assert "Player" in result or "Computer" in result or "Draw" in result
