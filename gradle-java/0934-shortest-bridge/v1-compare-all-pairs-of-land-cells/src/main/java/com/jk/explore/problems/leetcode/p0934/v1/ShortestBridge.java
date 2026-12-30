package com.jk.explore.problems.leetcode.p0934.v1;

import java.util.ArrayList;
import java.util.List;

public class ShortestBridge {

    public int shortestBridge(int[][] grid) {
        int n = grid.length;
        int[][] g = new int[n][];
        for (int i = 0; i < n; i++) g[i] = grid[i].clone();
        List<List<int[]>> islands = new ArrayList<>();
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] == 1) {
                    islands.add(new ArrayList<>());
                    fill(g, r, c, islands.getLast());
                }
            }
        }
        int best = Integer.MAX_VALUE;
        for (int[] a : islands.get(0))
            for (int[] b : islands.get(1)) best = Math.min(best, Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) - 1);
        return best;
    }

    private void fill(int[][] g, int r, int c, List<int[]> cells) {
        if (r < 0 || c < 0 || r == g.length || c == g.length || g[r][c] != 1) return;
        g[r][c] = 2;
        cells.add(new int[]{r, c});
        fill(g, r + 1, c, cells);
        fill(g, r - 1, c, cells);
        fill(g, r, c + 1, cells);
        fill(g, r, c - 1, cells);
    }
}
