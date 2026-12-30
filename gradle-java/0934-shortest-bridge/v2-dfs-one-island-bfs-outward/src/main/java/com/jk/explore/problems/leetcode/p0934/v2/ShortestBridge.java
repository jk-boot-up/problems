package com.jk.explore.problems.leetcode.p0934.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class ShortestBridge {

    private static final int[] D = {0, 1, 0, -1, 0};

    public int shortestBridge(int[][] grid) {
        int n = grid.length;
        int[][] g = new int[n][];
        for (int i = 0; i < n; i++) g[i] = grid[i].clone();
        Deque<int[]> queue = new ArrayDeque<>();
        for (int i = 0; i < n * n && queue.isEmpty(); i++) if (g[i / n][i % n] == 1) fill(g, i / n, i % n, queue);
        for (int flips = 0; ; flips++) {
            for (int k = queue.size(); k > 0; k--) {
                int[] c = queue.poll();
                for (int d = 0; d < 4; d++) {
                    int r = c[0] + D[d], q = c[1] + D[d + 1];
                    if (r < 0 || q < 0 || r == n || q == n || g[r][q] == 2) continue;
                    if (g[r][q] == 1) return flips;
                    g[r][q] = 2;
                    queue.add(new int[]{r, q});
                }
            }
        }
    }

    private void fill(int[][] g, int r, int c, Deque<int[]> queue) {
        if (r < 0 || c < 0 || r == g.length || c == g.length || g[r][c] != 1) return;
        g[r][c] = 2;
        queue.add(new int[]{r, c});
        for (int d = 0; d < 4; d++) fill(g, r + D[d], c + D[d + 1], queue);
    }
}
