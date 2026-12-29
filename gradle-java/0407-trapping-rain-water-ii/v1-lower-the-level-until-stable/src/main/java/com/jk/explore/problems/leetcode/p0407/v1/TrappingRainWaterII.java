package com.jk.explore.problems.leetcode.p0407.v1;

import java.util.*;

public class TrappingRainWaterII {

    public int trapRainWater(int[][] heightMap) {
        int m = heightMap.length, n = heightMap[0].length, water = 0;
        int[][] level = new int[m][n];
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++)
                level[r][c] = r == 0 || c == 0 || r == m - 1 || c == n - 1 ? heightMap[r][c] : Integer.MAX_VALUE;
        for (boolean changed = true; changed; ) {
            changed = false;
            for (int r = 1; r < m - 1; r++) {
                for (int c = 1; c < n - 1; c++) {
                    int low = Math.min(Math.min(level[r - 1][c], level[r + 1][c]), Math.min(level[r][c - 1], level[r][c + 1]));
                    int next = Math.max(heightMap[r][c], low);
                    if (next < level[r][c]) {
                        level[r][c] = next;
                        changed = true;
                    }
                }
            }
        }
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) water += level[r][c] - heightMap[r][c];
        return water;
    }
}
