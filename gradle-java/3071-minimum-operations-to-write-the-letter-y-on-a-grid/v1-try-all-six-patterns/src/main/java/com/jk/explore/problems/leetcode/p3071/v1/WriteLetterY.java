package com.jk.explore.problems.leetcode.p3071.v1;

import java.util.*;

public class WriteLetterY {

    public int minimumOperationsToWriteY(int[][] grid) {
        int n = grid.length, best = n * n;
        for (int a = 0; a < 3; a++) {
            for (int b = 0; b < 3; b++) {
                if (a == b) continue;
                int changes = 0;
                for (int r = 0; r < n; r++) {
                    for (int c = 0; c < n; c++) {
                        boolean y = r > n / 2 ? c == n / 2 : c == r || c + r == n - 1;
                        if (grid[r][c] != (y ? a : b)) changes++;
                    }
                }
                best = Math.min(best, changes);
            }
        }
        return best;
    }
}
