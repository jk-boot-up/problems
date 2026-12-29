package com.jk.explore.problems.leetcode.p0037.v1;

import java.util.*;

public class SudokuSolver {

    public void solveSudoku(char[][] board) {
        solve(board, 0);
    }

    private boolean solve(char[][] board, int cell) {
        if (cell == 81) return true;
        int r = cell / 9, c = cell % 9;
        if (board[r][c] != '.') return solve(board, cell + 1);
        for (char digit = '1'; digit <= '9'; digit++) {
            if (!fits(board, r, c, digit)) continue;
            board[r][c] = digit;
            if (solve(board, cell + 1)) return true;
            board[r][c] = '.';
        }
        return false;
    }

    private boolean fits(char[][] board, int r, int c, char digit) {
        for (int k = 0; k < 9; k++) {
            if (board[r][k] == digit || board[k][c] == digit) return false;
            if (board[r / 3 * 3 + k / 3][c / 3 * 3 + k % 3] == digit) return false;
        }
        return true;
    }
}
