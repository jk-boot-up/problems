package com.jk.explore.problems.leetcode.p2257.v2;

import java.util.*;

public class CountUnguarded {

    public int countUnguarded(int m, int n, int[][] guards, int[][] walls) {
        int[][] grid = new int[m][n]; // 0 free, 1 seen, 2 guard, 3 wall
        for (int[] g : guards) grid[g[0]][g[1]] = 2;
        for (int[] w : walls) grid[w[0]][w[1]] = 3;
        for (int r = 0; r < m; r++) {
            sweep(grid, r, 0, 0, 1);
            sweep(grid, r, n - 1, 0, -1);
        }
        for (int c = 0; c < n; c++) {
            sweep(grid, 0, c, 1, 0);
            sweep(grid, m - 1, c, -1, 0);
        }
        int free = 0;
        for (int[] row : grid) for (int x : row) if (x == 0) free++;
        return free;
    }

    private void sweep(int[][] grid, int r, int c, int dr, int dc) {
        boolean seen = false;
        for (; r >= 0 && c >= 0 && r < grid.length && c < grid[0].length; r += dr, c += dc) {
            if (grid[r][c] >= 2) seen = grid[r][c] == 2;
            else if (seen) grid[r][c] = 1;
        }
    }
}
