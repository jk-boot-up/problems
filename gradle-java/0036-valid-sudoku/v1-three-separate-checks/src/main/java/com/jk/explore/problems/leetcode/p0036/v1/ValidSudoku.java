package com.jk.explore.problems.leetcode.p0036.v1;

import java.util.*;

public class ValidSudoku {

    public boolean isValidSudoku(char[][] board) {
        for (int i = 0; i < 9; i++) {
            char[] column = new char[9], box = new char[9];
            for (int k = 0; k < 9; k++) {
                column[k] = board[k][i];
                box[k] = board[i / 3 * 3 + k / 3][i % 3 * 3 + k % 3];
            }
            if (repeats(board[i]) || repeats(column) || repeats(box)) return false;
        }
        return true;
    }

    private boolean repeats(char[] group) {
        boolean[] seen = new boolean[10];
        for (char c : group) {
            if (c == '.') continue;
            if (seen[c - '0']) return true;
            seen[c - '0'] = true;
        }
        return false;
    }
}
