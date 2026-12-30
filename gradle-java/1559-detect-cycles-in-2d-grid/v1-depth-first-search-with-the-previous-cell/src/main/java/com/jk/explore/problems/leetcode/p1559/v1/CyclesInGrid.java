package com.jk.explore.problems.leetcode.p1559.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class CyclesInGrid {

    public boolean containsCycle(char[][] grid) {
        int m = grid.length, n = grid[0].length;
        boolean[] seen = new boolean[m * n];
        int[][] directions = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
        for (int start = 0; start < m * n; start++) {
            if (seen[start]) continue;
            seen[start] = true;
            Deque<int[]> stack = new ArrayDeque<>(List.of(new int[]{start, -1}));
            while (!stack.isEmpty()) {
                int[] s = stack.pop();
                int r = s[0] / n, c = s[0] % n;
                for (int[] d : directions) {
                    int x = r + d[0], y = c + d[1], to = x * n + y;
                    if (x < 0 || y < 0 || x == m || y == n || grid[x][y] != grid[r][c] || to == s[1]) continue;
                    if (seen[to]) return true;
                    seen[to] = true;
                    stack.push(new int[]{to, s[0]});
                }
            }
        }
        return false;
    }
}
