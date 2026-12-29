package com.jk.explore.problems.leetcode.p0529.v2;

import java.util.*;

public class Minesweeper {

    public char[][] updateBoard(char[][] board, int[] click) {
        int r = click[0], c = click[1];
        if (board[r][c] == 'M') board[r][c] = 'X';
        else reveal(board, r, c);
        return board;
    }

    private void reveal(char[][] b, int r, int c) {
        if (r < 0 || c < 0 || r == b.length || c == b[0].length || b[r][c] != 'E') return;
        int mines = 0;
        for (int i = Math.max(0, r - 1); i <= Math.min(r + 1, b.length - 1); i++)
            for (int j = Math.max(0, c - 1); j <= Math.min(c + 1, b[0].length - 1); j++) if (b[i][j] == 'M') mines++;
        if (mines > 0) {
            b[r][c] = (char) ('0' + mines);
            return;
        }
        b[r][c] = 'B';
        for (int i = r - 1; i <= r + 1; i++) for (int j = c - 1; j <= c + 1; j++) reveal(b, i, j);
    }
}
