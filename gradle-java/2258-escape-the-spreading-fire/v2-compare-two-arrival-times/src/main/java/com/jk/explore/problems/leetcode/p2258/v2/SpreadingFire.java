package com.jk.explore.problems.leetcode.p2258.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class SpreadingFire {

    public int maximumMinutes(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] fire = times(grid, true), person = times(grid, false);
        if (person[m - 1][n - 1] < 0) return -1;
        if (fire[m - 1][n - 1] < 0) return 1_000_000_000;
        int spare = fire[m - 1][n - 1] - person[m - 1][n - 1];
        if (spare < 0) return -1;
        boolean above = person[m - 2][n - 1] >= 0 && fire[m - 2][n - 1] - person[m - 2][n - 1] > spare;
        boolean left = person[m - 1][n - 2] >= 0 && fire[m - 1][n - 2] - person[m - 1][n - 2] > spare;
        return above || left ? spare : spare - 1;
    }

    private int[][] times(int[][] grid, boolean fire) {
        int m = grid.length, n = grid[0].length;
        int[][] time = new int[m][n];
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                time[r][c] = -1;
                if (fire ? grid[r][c] != 1 : r + c > 0) continue;
                time[r][c] = 0;
                queue.add(new int[]{r, c});
            }
        }
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            for (int d = 0; d < 4; d++) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || time[r][c] >= 0) continue;
                time[r][c] = time[cell[0]][cell[1]] + 1;
                queue.add(new int[]{r, c});
            }
        }
        return time;
    }
}
