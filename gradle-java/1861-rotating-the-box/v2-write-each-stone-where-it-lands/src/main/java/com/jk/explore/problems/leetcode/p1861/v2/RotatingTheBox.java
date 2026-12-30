package com.jk.explore.problems.leetcode.p1861.v2;

import java.util.Arrays;

public class RotatingTheBox {

    public char[][] rotateTheBox(char[][] boxGrid) {
        int m = boxGrid.length, n = boxGrid[0].length;
        char[][] out = new char[n][m];
        for (char[] row : out) Arrays.fill(row, '.');
        for (int r = 0; r < m; r++) {
            int free = n - 1;
            for (int c = n - 1; c >= 0; c--) {
                if (boxGrid[r][c] == '#') out[free--][m - 1 - r] = '#';
                if (boxGrid[r][c] == '*') {
                    out[c][m - 1 - r] = '*';
                    free = c - 1;
                }
            }
        }
        return out;
    }
}
