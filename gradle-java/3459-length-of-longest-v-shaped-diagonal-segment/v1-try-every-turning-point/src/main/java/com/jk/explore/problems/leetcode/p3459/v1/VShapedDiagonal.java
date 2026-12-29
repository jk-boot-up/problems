package com.jk.explore.problems.leetcode.p3459.v1;

import java.util.*;

public class VShapedDiagonal {

    private static final int[] DR = {1, 1, -1, -1}, DC = {1, -1, -1, 1}; // clockwise

    public int lenOfVDiagonal(int[][] grid) {
        int best = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] != 1) continue;
                best = Math.max(best, 1);
                for (int d = 0; d < 4; d++) {
                    int first = arm(grid, r, c, d, 2);
                    for (int k = 1; k <= first; k++) {
                        int second = arm(grid, r + k * DR[d], c + k * DC[d], (d + 1) % 4, k % 2 == 1 ? 0 : 2);
                        best = Math.max(best, 1 + Math.max(first, k + second));
                    }
                }
            }
        }
        return best;
    }

    private int arm(int[][] grid, int r, int c, int d, int expected) {
        for (int length = 0; ; length++, expected = 2 - expected) {
            r += DR[d];
            c += DC[d];
            if (r < 0 || c < 0 || r == grid.length || c == grid[0].length || grid[r][c] != expected) return length;
        }
    }
}
