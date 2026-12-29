package com.jk.explore.problems.leetcode.p1463.v1;

import java.util.*;

public class CherryPickupTwo {

    private int[][] grid;
    private Integer[][][] memo;

    public int cherryPickup(int[][] grid) {
        this.grid = grid;
        int n = grid[0].length;
        memo = new Integer[grid.length][n][n];
        return collect(0, 0, n - 1);
    }

    private int collect(int r, int a, int b) {
        if (r == grid.length) return 0;
        int n = grid[0].length;
        if (a < 0 || b < 0 || a == n || b == n) return -1; // outside: worse than any valid way
        if (memo[r][a][b] != null) return memo[r][a][b];
        int below = 0;
        for (int p = a - 1; p <= a + 1; p++)
            for (int q = b - 1; q <= b + 1; q++) below = Math.max(below, collect(r + 1, p, q));
        return memo[r][a][b] = below + grid[r][a] + (a == b ? 0 : grid[r][b]);
    }
}
