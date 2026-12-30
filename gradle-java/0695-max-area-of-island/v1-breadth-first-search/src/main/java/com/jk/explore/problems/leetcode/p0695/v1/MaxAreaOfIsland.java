package com.jk.explore.problems.leetcode.p0695.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class MaxAreaOfIsland {

    public int maxAreaOfIsland(int[][] grid) {
        int m = grid.length, n = grid[0].length, best = 0;
        boolean[] seen = new boolean[m * n];
        for (int start = 0; start < m * n; start++) {
            if (grid[start / n][start % n] == 0 || seen[start]) continue;
            seen[start] = true;
            Deque<Integer> queue = new ArrayDeque<>(List.of(start));
            int area = 0;
            while (!queue.isEmpty()) {
                int cell = queue.poll();
                area++;
                for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                    int r = cell / n + d[0], c = cell % n + d[1];
                    if (r < 0 || c < 0 || r == m || c == n || grid[r][c] == 0 || seen[r * n + c]) continue;
                    seen[r * n + c] = true;
                    queue.add(r * n + c);
                }
            }
            best = Math.max(best, area);
        }
        return best;
    }
}
