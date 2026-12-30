package com.jk.explore.problems.leetcode.p1293.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class ShortestPathObstacles {

    public int shortestPath(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        boolean[][][] seen = new boolean[m][n][k + 1];
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0, 0, 0});
        seen[0][0][0] = true;
        int[] d = {0, 1, 0, -1, 0};
        while (!queue.isEmpty()) {
            int[] s = queue.poll();
            if (s[0] == m - 1 && s[1] == n - 1) return s[3];
            for (int i = 0; i < 4; i++) {
                int r = s[0] + d[i], c = s[1] + d[i + 1];
                if (r < 0 || c < 0 || r == m || c == n) continue;
                int used = s[2] + grid[r][c];
                if (used > k || seen[r][c][used]) continue;
                seen[r][c][used] = true;
                queue.add(new int[]{r, c, used, s[3] + 1});
            }
        }
        return -1;
    }
}
