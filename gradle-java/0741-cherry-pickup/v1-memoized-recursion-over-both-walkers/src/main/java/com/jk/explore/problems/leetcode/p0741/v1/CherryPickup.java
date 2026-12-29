package com.jk.explore.problems.leetcode.p0741.v1;

import java.util.*;

public class CherryPickup {

    private int[][] grid;
    private Integer[][][] memo;

    public int cherryPickup(int[][] grid) {
        int n = grid.length;
        this.grid = grid;
        memo = new Integer[n][n][n];
        return Math.max(0, best(0, 0, 0));
    }

    private int best(int r1, int c1, int r2) {
        int n = grid.length, c2 = r1 + c1 - r2;
        if (r1 == n || c1 == n || r2 == n || c2 == n || grid[r1][c1] < 0 || grid[r2][c2] < 0) return -1_000_000;
        if (r1 == n - 1 && c1 == n - 1) return grid[r1][c1];
        if (memo[r1][c1][r2] != null) return memo[r1][c1][r2];
        int next = Math.max(Math.max(best(r1 + 1, c1, r2 + 1), best(r1, c1 + 1, r2)), Math.max(best(r1 + 1, c1, r2), best(r1, c1 + 1, r2 + 1)));
        return memo[r1][c1][r2] = next + grid[r1][c1] + (r1 == r2 ? 0 : grid[r2][c2]);
    }
}
