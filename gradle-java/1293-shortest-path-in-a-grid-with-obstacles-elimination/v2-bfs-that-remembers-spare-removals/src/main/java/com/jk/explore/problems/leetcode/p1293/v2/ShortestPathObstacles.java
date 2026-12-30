package com.jk.explore.problems.leetcode.p1293.v2;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;

public class ShortestPathObstacles {

    public int shortestPath(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        if (k >= m + n - 3) return m + n - 2;
        int[][] best = new int[m][n];
        for (int[] row : best) Arrays.fill(row, -1);
        best[0][0] = k;
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0, k});
        int[] d = {0, 1, 0, -1, 0};
        for (int steps = 0; !queue.isEmpty(); steps++) {
            for (int size = queue.size(); size > 0; size--) {
                int[] s = queue.poll();
                if (s[0] == m - 1 && s[1] == n - 1) return steps;
                for (int i = 0; i < 4; i++) {
                    int r = s[0] + d[i], c = s[1] + d[i + 1];
                    if (r < 0 || c < 0 || r == m || c == n) continue;
                    int left = s[2] - grid[r][c];
                    if (left <= best[r][c]) continue;
                    best[r][c] = left;
                    queue.add(new int[]{r, c, left});
                }
            }
        }
        return -1;
    }
}
