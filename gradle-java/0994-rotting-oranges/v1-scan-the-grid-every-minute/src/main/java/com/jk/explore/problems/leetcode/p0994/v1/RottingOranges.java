package com.jk.explore.problems.leetcode.p0994.v1;

import java.util.*;

public class RottingOranges {

    public int orangesRotting(int[][] grid) {
        int minutes = 0;
        while (spread(grid, minutes + 2)) minutes++;
        for (int[] row : grid) for (int cell : row) if (cell == 1) return -1;
        return minutes;
    }

    private boolean spread(int[][] grid, int rotten) {
        boolean changed = false;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == rotten)
                    changed |= infect(grid, r - 1, c, rotten + 1) | infect(grid, r + 1, c, rotten + 1)
                            | infect(grid, r, c - 1, rotten + 1) | infect(grid, r, c + 1, rotten + 1);
            }
        }
        return changed;
    }

    private boolean infect(int[][] grid, int r, int c, int value) {
        if (r < 0 || c < 0 || r == grid.length || c == grid[0].length || grid[r][c] != 1) return false;
        grid[r][c] = value;
        return true;
    }
}
