package com.jk.explore.problems.leetcode.p0407.v2;

import java.util.Comparator;
import java.util.PriorityQueue;

public class TrappingRainWaterII {

    public int trapRainWater(int[][] heightMap) {
        int m = heightMap.length, n = heightMap[0].length, water = 0;
        boolean[][] seen = new boolean[m][n];
        PriorityQueue<int[]> wall = new PriorityQueue<>(Comparator.comparingInt(a -> a[2]));
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (r > 0 && c > 0 && r < m - 1 && c < n - 1) continue;
                seen[r][c] = true;
                wall.add(new int[]{r, c, heightMap[r][c]});
            }
        }
        int[] d = {0, 1, 0, -1, 0};
        while (!wall.isEmpty()) {
            int[] w = wall.poll();
            for (int i = 0; i < 4; i++) {
                int r = w[0] + d[i], c = w[1] + d[i + 1];
                if (r < 0 || c < 0 || r == m || c == n || seen[r][c]) continue;
                seen[r][c] = true;
                water += Math.max(0, w[2] - heightMap[r][c]);
                wall.add(new int[]{r, c, Math.max(w[2], heightMap[r][c])});
            }
        }
        return water;
    }
}
