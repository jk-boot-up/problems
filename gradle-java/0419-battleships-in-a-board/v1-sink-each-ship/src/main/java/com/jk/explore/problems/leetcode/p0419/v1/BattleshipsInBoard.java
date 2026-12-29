package com.jk.explore.problems.leetcode.p0419.v1;

import java.util.*;

public class BattleshipsInBoard {

    public int countBattleships(char[][] board) {
        boolean[][] seen = new boolean[board.length][board[0].length];
        int ships = 0;
        for (int r = 0; r < board.length; r++)
            for (int c = 0; c < board[0].length; c++) if (mark(board, seen, r, c)) ships++;
        return ships;
    }

    private boolean mark(char[][] board, boolean[][] seen, int r, int c) {
        if (r < 0 || c < 0 || r == board.length || c == board[0].length || seen[r][c] || board[r][c] == '.') return false;
        seen[r][c] = true;
        mark(board, seen, r + 1, c);
        mark(board, seen, r - 1, c);
        mark(board, seen, r, c + 1);
        mark(board, seen, r, c - 1);
        return true;
    }
}
