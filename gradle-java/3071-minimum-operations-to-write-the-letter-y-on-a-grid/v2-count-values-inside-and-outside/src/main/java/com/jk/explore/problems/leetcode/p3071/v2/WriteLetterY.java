package com.jk.explore.problems.leetcode.p3071.v2;

import java.util.*;

public class WriteLetterY {

    public int minimumOperationsToWriteY(int[][] grid) {
        int n = grid.length, keep = 0;
        int[] inside = new int[3], outside = new int[3];
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                boolean y = r <= n / 2 ? c == r || c == n - 1 - r : c == n / 2;
                (y ? inside : outside)[grid[r][c]]++;
            }
        }
        for (int a = 0; a < 3; a++)
            for (int b = 0; b < 3; b++) if (a != b) keep = Math.max(keep, inside[a] + outside[b]);
        return n * n - keep;
    }
}
