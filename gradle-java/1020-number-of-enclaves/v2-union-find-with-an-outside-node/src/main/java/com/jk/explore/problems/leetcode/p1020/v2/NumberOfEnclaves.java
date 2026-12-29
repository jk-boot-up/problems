package com.jk.explore.problems.leetcode.p1020.v2;

import java.util.*;

public class NumberOfEnclaves {

    public int numEnclaves(int[][] grid) {
        int m = grid.length, n = grid[0].length, outside = m * n, enclosed = 0;
        int[] parent = new int[m * n + 1];
        for (int i = 0; i <= outside; i++) parent[i] = i;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0) continue;
                int cell = r * n + c;
                if (r == 0 || c == 0 || r == m - 1 || c == n - 1) parent[find(parent, cell)] = find(parent, outside);
                if (r > 0 && grid[r - 1][c] == 1) parent[find(parent, cell)] = find(parent, cell - n);
                if (c > 0 && grid[r][c - 1] == 1) parent[find(parent, cell)] = find(parent, cell - 1);
            }
        }
        for (int i = 0; i < outside; i++) if (grid[i / n][i % n] == 1 && find(parent, i) != find(parent, outside)) enclosed++;
        return enclosed;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
