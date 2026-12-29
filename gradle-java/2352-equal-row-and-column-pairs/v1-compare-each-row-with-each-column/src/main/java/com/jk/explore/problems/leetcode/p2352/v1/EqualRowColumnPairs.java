package com.jk.explore.problems.leetcode.p2352.v1;

import java.util.*;

public class EqualRowColumnPairs {

    public int equalPairs(int[][] grid) {
        int n = grid.length, pairs = 0;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                int i = 0;
                while (i < n && grid[r][i] == grid[i][c]) i++;
                if (i == n) pairs++;
            }
        }
        return pairs;
    }
}
