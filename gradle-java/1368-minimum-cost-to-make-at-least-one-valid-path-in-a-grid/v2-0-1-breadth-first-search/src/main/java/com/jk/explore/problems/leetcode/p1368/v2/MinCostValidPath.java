package com.jk.explore.problems.leetcode.p1368.v2;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class MinCostValidPath {

    public int minCost(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] move = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}}, cost = new int[m][n];
        for (int[] row : cost) Arrays.fill(row, Integer.MAX_VALUE);
        cost[0][0] = 0;
        Deque<int[]> queue = new ArrayDeque<>(List.of(new int[]{0, 0}));
        while (!queue.isEmpty()) {
            int[] p = queue.pollFirst();
            for (int d = 0; d < 4; d++) {
                int r = p[0] + move[d][0], c = p[1] + move[d][1];
                if (r < 0 || c < 0 || r == m || c == n) continue;
                int step = grid[p[0]][p[1]] == d + 1 ? 0 : 1, total = cost[p[0]][p[1]] + step;
                if (total >= cost[r][c]) continue;
                cost[r][c] = total;
                if (step == 0) queue.addFirst(new int[]{r, c});
                else queue.addLast(new int[]{r, c});
            }
        }
        return cost[m - 1][n - 1];
    }
}
