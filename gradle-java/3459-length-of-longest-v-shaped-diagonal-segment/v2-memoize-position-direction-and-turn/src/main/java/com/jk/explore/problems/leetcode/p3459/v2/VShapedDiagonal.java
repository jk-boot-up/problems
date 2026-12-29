package com.jk.explore.problems.leetcode.p3459.v2;

import java.util.*;

public class VShapedDiagonal {

    private static final int[] DR = {1, 1, -1, -1}, DC = {1, -1, -1, 1}; // clockwise
    private int[][] grid;
    private int[][][] memo;

    public int lenOfVDiagonal(int[][] grid) {
        this.grid = grid;
        memo = new int[grid.length][grid[0].length][8];
        int best = 0;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++)
                for (int d = 0; d < 4 && grid[r][c] == 1; d++) best = Math.max(best, 1 + go(r + DR[d], c + DC[d], 2, d, false));
        return best;
    }

    private int go(int r, int c, int expected, int d, boolean turned) {
        if (r < 0 || c < 0 || r == grid.length || c == grid[0].length || grid[r][c] != expected) return 0;
        int state = turned ? d + 4 : d;
        if (memo[r][c][state] > 0) return memo[r][c][state];
        int length = go(r + DR[d], c + DC[d], 2 - expected, d, turned);
        if (!turned) {
            int e = (d + 1) % 4;
            length = Math.max(length, go(r + DR[e], c + DC[e], 2 - expected, e, true));
        }
        return memo[r][c][state] = 1 + length;
    }
}
