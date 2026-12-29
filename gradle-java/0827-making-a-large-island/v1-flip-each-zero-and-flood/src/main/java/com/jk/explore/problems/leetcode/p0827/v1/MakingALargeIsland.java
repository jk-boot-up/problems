package com.jk.explore.problems.leetcode.p0827.v1;

import java.util.*;

public class MakingALargeIsland {

    public int largestIsland(int[][] grid) {
        int n = grid.length, best = 0;
        boolean full = true;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 1) continue;
                full = false;
                grid[r][c] = 1;
                best = Math.max(best, count(grid, r, c, new boolean[n][n]));
                grid[r][c] = 0;
            }
        }
        return full ? n * n : best;
    }

    private int count(int[][] g, int r, int c, boolean[][] seen) {
        if (r < 0 || c < 0 || r == g.length || c == g.length || g[r][c] == 0 || seen[r][c]) return 0;
        seen[r][c] = true;
        return 1 + count(g, r + 1, c, seen) + count(g, r - 1, c, seen) + count(g, r, c + 1, seen) + count(g, r, c - 1, seen);
    }
}
