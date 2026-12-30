package com.jk.explore.problems.leetcode.p2258.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class SpreadingFire {

    public int maximumMinutes(int[][] grid) {
        int cells = grid.length * grid[0].length;
        int[][] fire = fireTimes(grid);
        if (arrives(grid, fire, cells)) return 1_000_000_000;
        int lo = -1, hi = cells - 1;
        while (lo < hi) {
            int mid = (lo + hi + 1) >>> 1;
            if (arrives(grid, fire, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private int[][] fireTimes(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] time = new int[m][n];
        Deque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                time[r][c] = grid[r][c] == 1 ? 0 : Integer.MAX_VALUE;
                if (grid[r][c] == 1) queue.add(new int[]{r, c});
            }
        }
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            for (int d = 0; d < 4; d++) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || time[r][c] != Integer.MAX_VALUE) continue;
                time[r][c] = time[cell[0]][cell[1]] + 1;
                queue.add(new int[]{r, c});
            }
        }
        return time;
    }

    private boolean arrives(int[][] grid, int[][] fire, int wait) {
        int m = grid.length, n = grid[0].length;
        boolean[][] seen = new boolean[m][n];
        seen[0][0] = true;
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0, wait});
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            int now = cell[2] + 1;
            for (int d = 0; d < 4; d++) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || seen[r][c]) continue;
                if (r == m - 1 && c == n - 1 && now <= fire[r][c]) return true;
                if (now >= fire[r][c]) continue;
                seen[r][c] = true;
                queue.add(new int[]{r, c, now});
            }
        }
        return false;
    }
}
