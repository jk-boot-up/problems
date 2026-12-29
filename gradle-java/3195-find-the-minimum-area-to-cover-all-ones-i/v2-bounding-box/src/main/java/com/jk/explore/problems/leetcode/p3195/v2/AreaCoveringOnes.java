package com.jk.explore.problems.leetcode.p3195.v2;

import java.util.*;

public class AreaCoveringOnes {

    public int minimumArea(int[][] grid) {
        int top = grid.length, bottom = -1, left = grid[0].length, right = -1;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 0) continue;
                top = Math.min(top, r);
                bottom = r;
                left = Math.min(left, c);
                right = Math.max(right, c);
            }
        }
        return (bottom - top + 1) * (right - left + 1);
    }
}
