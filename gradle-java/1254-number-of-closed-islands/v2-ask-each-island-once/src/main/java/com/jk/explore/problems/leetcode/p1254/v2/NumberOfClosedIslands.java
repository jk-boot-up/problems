package com.jk.explore.problems.leetcode.p1254.v2;

import java.util.*;

public class NumberOfClosedIslands {

    public int closedIsland(int[][] grid) {
        int closed = 0;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++) if (grid[r][c] == 0 && enclosed(grid, r, c)) closed++;
        return closed;
    }

    private boolean enclosed(int[][] grid, int r, int c) {
        if (r < 0 || c < 0 || r == grid.length || c == grid[0].length) return false;
        if (grid[r][c] != 0) return true;
        grid[r][c] = 2;
        return enclosed(grid, r + 1, c) & enclosed(grid, r - 1, c) & enclosed(grid, r, c + 1) & enclosed(grid, r, c - 1);
    }
}
