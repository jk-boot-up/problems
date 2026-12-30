package com.jk.explore.problems.leetcode.p2503.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class GridQueries {

    public int[] maxPoints(int[][] grid, int[] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < out.length; q++) out[q] = reach(grid, queries[q]);
        return out;
    }

    private int reach(int[][] grid, int limit) {
        int m = grid.length, n = grid[0].length, points = 0;
        if (grid[0][0] >= limit) return 0;
        boolean[][] seen = new boolean[m][n];
        seen[0][0] = true;
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0});
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            points++;
            for (int d = 0; d < 4; d++) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || seen[r][c] || grid[r][c] >= limit) continue;
                seen[r][c] = true;
                queue.add(new int[]{r, c});
            }
        }
        return points;
    }
}
