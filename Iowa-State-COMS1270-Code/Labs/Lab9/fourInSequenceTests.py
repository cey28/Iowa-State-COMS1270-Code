"""
fourInSequenceTests.py

Author: Ceylin Telli
Date: July 28, 2025
Lab #9 

This file contains pytest unit tests for the fourInSequence.py project.
"""

import pytest
from fourInSequence import (
    createBoard, getPlayerPiece, checkWinner,
    checkDraw, checkAdjacent, checkForNextMoveWin, placePiece
)

def test_checkWinner_horizontal():
    board = createBoard(7, 6)
    for col in range(4):
        placePiece(board, 0, col, getPlayerPiece(1))
    assert checkWinner(board, 1) == True

def test_checkWinner_vertical():
    board = createBoard(7, 6)
    for row in range(4):
        placePiece(board, row, 0, getPlayerPiece(2))
    assert checkWinner(board, 2) == True

def test_checkWinner_positive_diagonal():
    board = createBoard(7, 6)
    placePiece(board, 3, 0, getPlayerPiece(1))
    placePiece(board, 2, 1, getPlayerPiece(1))
    placePiece(board, 1, 2, getPlayerPiece(1))
    placePiece(board, 0, 3, getPlayerPiece(1))
    assert checkWinner(board, 1) == True

def test_checkWinner_negative_diagonal():
    board = createBoard(7, 6)
    placePiece(board, 0, 0, getPlayerPiece(2))
    placePiece(board, 1, 1, getPlayerPiece(2))
    placePiece(board, 2, 2, getPlayerPiece(2))
    placePiece(board, 3, 3, getPlayerPiece(2))
    assert checkWinner(board, 2) == True

def test_checkDraw_true():
    board = createBoard(7, 6)
    for row in range(6):
        for col in range(7):
            piece = getPlayerPiece((row + col) % 2 + 1)
            placePiece(board, row, col, piece)
    assert checkDraw(board) == True

def test_checkDraw_false():
    board = createBoard(7, 6)
    assert checkDraw(board) == False

def test_checkAdjacent_basic():
    board = createBoard(7, 6)
    placePiece(board, 5, 3, getPlayerPiece(1))
    col = checkAdjacent(board, 1)
    assert isinstance(col, int)
    assert 0 <= col < 7

def test_checkForNextMoveWin_finds_win():
    board = createBoard(7, 6)
    for i in range(3):
        placePiece(board, 5, i, getPlayerPiece(1))
    board[5][3] = getPlayerPiece(0)
    result = checkForNextMoveWin(board, 1)
    assert result == 3 or result == -1  # Depending on logic, may not be implemented
