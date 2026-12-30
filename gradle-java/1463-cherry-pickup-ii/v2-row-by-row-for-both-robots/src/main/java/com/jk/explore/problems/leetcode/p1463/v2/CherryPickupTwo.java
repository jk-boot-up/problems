package com.jk.explore.problems.leetcode.p1463.v2;

import java.util.Arrays;

public class CherryPickupTwo {

    public int cherryPickup(int[][] grid) {
        int n = grid[0].length;
        int[][] best = new int[n][n];
        for (int[] row : best) Arrays.fill(row, -1);
        best[0][n - 1] = grid[0][0] + grid[0][n - 1];
        for (int r = 1; r < grid.length; r++) {
            int[][] next = new int[n][n];
            for (int a = 0; a < n; a++) {
                for (int b = 0; b < n; b++) {
                    next[a][b] = -1;
                    if (a > b) continue;
                    for (int p = Math.max(0, a - 1); p <= Math.min(n - 1, a + 1); p++)
                        for (int q = Math.max(0, b - 1); q <= Math.min(n - 1, b + 1); q++) next[a][b] = Math.max(next[a][b], best[p][q]);
                    if (next[a][b] >= 0) next[a][b] += a == b ? grid[r][a] : grid[r][a] + grid[r][b];
                }
            }
            best = next;
        }
        int max = 0;
        for (int[] row : best) for (int x : row) max = Math.max(max, x);
        return max;
    }
}
