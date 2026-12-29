package com.jk.explore.problems.leetcode.p1559.v2;

import java.util.*;

public class CyclesInGrid {

    public boolean containsCycle(char[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[] parent = new int[m * n];
        for (int i = 0; i < parent.length; i++) parent[i] = i;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (c + 1 < n && grid[r][c] == grid[r][c + 1] && !union(parent, r * n + c, r * n + c + 1)) return true;
                if (r + 1 < m && grid[r][c] == grid[r + 1][c] && !union(parent, r * n + c, r * n + n + c)) return true;
            }
        }
        return false;
    }

    private boolean union(int[] parent, int a, int b) {
        a = find(parent, a);
        b = find(parent, b);
        parent[a] = b;
        return a != b;
    }

    private int find(int[] parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
