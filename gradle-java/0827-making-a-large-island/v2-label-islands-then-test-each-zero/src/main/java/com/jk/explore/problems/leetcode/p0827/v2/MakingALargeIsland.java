package com.jk.explore.problems.leetcode.p0827.v2;

import java.util.ArrayList;
import java.util.List;

public class MakingALargeIsland {

    public int largestIsland(int[][] grid) {
        int n = grid.length, best = 0;
        int[][] g = new int[n][];
        for (int i = 0; i < n; i++) g[i] = grid[i].clone();
        List<Integer> size = new ArrayList<>(List.of(0, 0)); // ids start at 2
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] == 1) {
                    size.add(fill(g, r, c, size.size()));
                    best = Math.max(best, size.getLast());
                }
            }
        }
        int[] d = {0, 1, 0, -1, 0};
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] != 0) continue;
                int total = 1;
                int[] ids = new int[4];
                for (int k = 0; k < 4; k++) {
                    int a = r + d[k], b = c + d[k + 1];
                    int id = a < 0 || b < 0 || a == n || b == n ? 0 : g[a][b];
                    boolean counted = false;
                    for (int j = 0; j < k; j++) counted |= ids[j] == id;
                    ids[k] = id;
                    if (!counted) total += size.get(id);
                }
                best = Math.max(best, total);
            }
        }
        return best;
    }

    private int fill(int[][] g, int r, int c, int id) {
        if (r < 0 || c < 0 || r == g.length || c == g.length || g[r][c] != 1) return 0;
        g[r][c] = id;
        return 1 + fill(g, r + 1, c, id) + fill(g, r - 1, c, id) + fill(g, r, c + 1, id) + fill(g, r, c - 1, id);
    }
}
