package com.jk.explore.problems.leetcode.p0063.v1;

import java.util.*;

public class UniquePathsII {

    public int uniquePathsWithObstacles(int[][] obstacleGrid) {
        return ways(obstacleGrid, obstacleGrid.length - 1, obstacleGrid[0].length - 1);
    }

    private int ways(int[][] grid, int r, int c) {
        if (r < 0 || c < 0 || grid[r][c] == 1) return 0;
        if (r == 0 && c == 0) return 1;
        return ways(grid, r - 1, c) + ways(grid, r, c - 1);
    }
}
