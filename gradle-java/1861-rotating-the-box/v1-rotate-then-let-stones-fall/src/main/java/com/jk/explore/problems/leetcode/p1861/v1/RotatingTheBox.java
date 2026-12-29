package com.jk.explore.problems.leetcode.p1861.v1;

import java.util.*;

public class RotatingTheBox {

    public char[][] rotateTheBox(char[][] boxGrid) {
        int m = boxGrid.length, n = boxGrid[0].length;
        char[][] out = new char[n][m];
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) out[c][m - 1 - r] = boxGrid[r][c];
        for (int r = n - 2; r >= 0; r--) {
            for (int c = 0; c < m; c++) {
                for (int at = r; at + 1 < n && out[at][c] == '#' && out[at + 1][c] == '.'; at++) {
                    out[at][c] = '.';
                    out[at + 1][c] = '#';
                }
            }
        }
        return out;
    }
}
