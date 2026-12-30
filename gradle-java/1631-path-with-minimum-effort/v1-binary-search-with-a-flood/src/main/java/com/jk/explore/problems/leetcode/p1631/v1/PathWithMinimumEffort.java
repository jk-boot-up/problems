package com.jk.explore.problems.leetcode.p1631.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class PathWithMinimumEffort {

    public int minimumEffortPath(int[][] heights) {
        int low = 0, high = 1_000_000;
        while (low < high) {
            int limit = (low + high) >>> 1;
            if (reaches(heights, limit)) high = limit;
            else low = limit + 1;
        }
        return low;
    }

    private boolean reaches(int[][] h, int limit) {
        int m = h.length, n = h[0].length;
        boolean[] seen = new boolean[m * n];
        Deque<Integer> stack = new ArrayDeque<>(List.of(0));
        seen[0] = true;
        while (!stack.isEmpty()) {
            int cell = stack.pop();
            for (int[] d : new int[][]{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == m || c == n || seen[r * n + c]) continue;
                if (Math.abs(h[r][c] - h[cell / n][cell % n]) > limit) continue;
                seen[r * n + c] = true;
                stack.push(r * n + c);
            }
        }
        return seen[m * n - 1];
    }
}
