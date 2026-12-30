package com.jk.explore.problems.leetcode.p2812.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class SafestPathInGrid {

    private int[][] far;

    public int maximumSafenessFactor(List<List<Integer>> grid) {
        int n = grid.size();
        far = new int[n][n];
        for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) far[r][c] = grid.get(r).get(c) == 1 ? 0 : 2 * n;
        for (int r = 0; r < n; r++) // distances from above and left, then from below and right
            for (int c = 0; c < n; c++) {
                if (r > 0) far[r][c] = Math.min(far[r][c], far[r - 1][c] + 1);
                if (c > 0) far[r][c] = Math.min(far[r][c], far[r][c - 1] + 1);
            }
        for (int r = n - 1; r >= 0; r--)
            for (int c = n - 1; c >= 0; c--) {
                if (r < n - 1) far[r][c] = Math.min(far[r][c], far[r + 1][c] + 1);
                if (c < n - 1) far[r][c] = Math.min(far[r][c], far[r][c + 1] + 1);
            }
        int limit = Math.min(far[0][0], far[n - 1][n - 1]);
        while (!reaches(limit)) limit--;
        return limit;
    }

    private boolean reaches(int limit) {
        int n = far.length;
        boolean[][] seen = new boolean[n][n];
        Deque<int[]> stack = new ArrayDeque<>();
        stack.push(new int[]{0, 0});
        while (!stack.isEmpty()) {
            int[] q = stack.pop();
            int r = q[0], c = q[1];
            if (r < 0 || c < 0 || r == n || c == n || seen[r][c] || far[r][c] < limit) continue;
            if (r == n - 1 && c == n - 1) return true;
            seen[r][c] = true;
            stack.push(new int[]{r - 1, c});
            stack.push(new int[]{r, c - 1});
            stack.push(new int[]{r + 1, c});
            stack.push(new int[]{r, c + 1});
        }
        return false;
    }
}
