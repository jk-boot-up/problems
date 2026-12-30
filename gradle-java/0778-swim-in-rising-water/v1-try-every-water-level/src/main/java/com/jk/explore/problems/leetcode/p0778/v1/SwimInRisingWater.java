package com.jk.explore.problems.leetcode.p0778.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class SwimInRisingWater {

    public int swimInWater(int[][] grid) {
        int time = Math.max(grid[0][0], grid[grid.length - 1][grid.length - 1]);
        while (!reaches(grid, time)) time++;
        return time;
    }

    private boolean reaches(int[][] grid, int time) {
        int n = grid.length;
        boolean[] seen = new boolean[n * n];
        Deque<Integer> stack = new ArrayDeque<>(List.of(0));
        seen[0] = true;
        while (!stack.isEmpty()) {
            int cell = stack.pop();
            if (cell == n * n - 1) return true;
            for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == n || c == n || grid[r][c] > time || seen[r * n + c]) continue;
                seen[r * n + c] = true;
                stack.push(r * n + c);
            }
        }
        return false;
    }
}
