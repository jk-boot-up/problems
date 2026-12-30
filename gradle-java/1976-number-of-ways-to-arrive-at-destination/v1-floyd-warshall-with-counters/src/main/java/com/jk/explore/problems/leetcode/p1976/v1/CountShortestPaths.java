package com.jk.explore.problems.leetcode.p1976.v1;

import java.util.Arrays;

public class CountShortestPaths {

    public int countPaths(int n, int[][] roads) {
        long far = Long.MAX_VALUE / 4;
        long[][] time = new long[n][n], ways = new long[n][n];
        for (int i = 0; i < n; i++) {
            Arrays.fill(time[i], far);
            time[i][i] = 0;
            ways[i][i] = 1;
        }
        for (int[] r : roads) {
            time[r[0]][r[1]] = time[r[1]][r[0]] = r[2];
            ways[r[0]][r[1]] = ways[r[1]][r[0]] = 1;
        }
        for (int k = 0; k < n; k++) {
            for (int i = 0; i < n; i++) {
                for (int j = 0; j < n; j++) {
                    if (i == k || j == k || time[i][k] + time[k][j] >= far) continue;
                    long t = time[i][k] + time[k][j], w = ways[i][k] * ways[k][j] % 1_000_000_007;
                    if (t < time[i][j]) {
                        time[i][j] = t;
                        ways[i][j] = w;
                    } else if (t == time[i][j]) ways[i][j] = (ways[i][j] + w) % 1_000_000_007;
                }
            }
        }
        return (int) ways[0][n - 1];
    }
}
