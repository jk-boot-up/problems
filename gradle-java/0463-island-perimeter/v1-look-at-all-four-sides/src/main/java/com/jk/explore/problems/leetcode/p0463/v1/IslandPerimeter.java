package com.jk.explore.problems.leetcode.p0463.v1;

import java.util.*;

public class IslandPerimeter {

    public int islandPerimeter(int[][] grid) {
        int perimeter = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 0) continue;
                perimeter += water(grid, r - 1, c) + water(grid, r + 1, c) + water(grid, r, c - 1) + water(grid, r, c + 1);
            }
        }
        return perimeter;
    }

    private int water(int[][] grid, int r, int c) {
        return r < 0 || c < 0 || r == grid.length || c == grid[0].length || grid[r][c] == 0 ? 1 : 0;
    }
}
