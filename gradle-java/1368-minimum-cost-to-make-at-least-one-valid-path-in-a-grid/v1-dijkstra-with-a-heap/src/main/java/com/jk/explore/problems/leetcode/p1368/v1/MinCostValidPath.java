package com.jk.explore.problems.leetcode.p1368.v1;

import java.util.Comparator;
import java.util.PriorityQueue;

public class MinCostValidPath {

    public int minCost(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] move = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        boolean[][] done = new boolean[m][n];
        PriorityQueue<int[]> queue = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        queue.add(new int[]{0, 0, 0});
        while (true) {
            int[] p = queue.poll();
            int r = p[1], c = p[2];
            if (r == m - 1 && c == n - 1) return p[0];
            if (done[r][c]) continue;
            done[r][c] = true;
            for (int d = 0; d < 4; d++) {
                int x = r + move[d][0], y = c + move[d][1];
                if (x >= 0 && y >= 0 && x < m && y < n && !done[x][y])
                    queue.add(new int[]{p[0] + (grid[r][c] == d + 1 ? 0 : 1), x, y});
            }
        }
    }
}
