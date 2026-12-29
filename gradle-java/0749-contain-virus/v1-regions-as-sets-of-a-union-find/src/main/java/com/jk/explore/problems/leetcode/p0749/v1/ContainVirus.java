package com.jk.explore.problems.leetcode.p0749.v1;

import java.util.*;

public class ContainVirus {

    private static final int[][] DIRS = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
    private int[] parent;

    public int containVirus(int[][] isInfected) {
        int m = isInfected.length, n = isInfected[0].length, total = 0;
        int[][] g = new int[m][];
        for (int r = 0; r < m; r++) g[r] = isInfected[r].clone();
        while (true) {
            joinRegions(g);
            int[] threatened = new int[m * n], walls = new int[m * n];
            int worst = 0;
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) {
                    if (g[r][c] != 0) continue;
                    int[] around = regionsAround(g, r, c);
                    for (int i = 0; i < 4; i++) {
                        if (around[i] < 0) continue;
                        walls[around[i]]++;
                        boolean known = false;
                        for (int j = 0; j < i; j++) known |= around[j] == around[i];
                        if (!known) threatened[around[i]]++;
                    }
                }
            }
            for (int i = 0; i < m * n; i++) if (threatened[i] > threatened[worst]) worst = i;
            if (threatened[worst] == 0) return total;
            total += walls[worst];
            g = nextDay(g, worst);
        }
    }

    private void joinRegions(int[][] g) {
        int m = g.length, n = g[0].length;
        parent = new int[m * n];
        for (int i = 0; i < m * n; i++) parent[i] = i;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (g[r][c] != 1) continue;
                if (r > 0 && g[r - 1][c] == 1) parent[find(r * n + c)] = find((r - 1) * n + c);
                if (c > 0 && g[r][c - 1] == 1) parent[find(r * n + c)] = find(r * n + c - 1);
            }
        }
    }

    private int[] regionsAround(int[][] g, int r, int c) {
        int[] around = new int[4];
        for (int i = 0; i < 4; i++) {
            int a = r + DIRS[i][0], b = c + DIRS[i][1];
            boolean infected = a >= 0 && b >= 0 && a < g.length && b < g[0].length && g[a][b] == 1;
            around[i] = infected ? find(a * g[0].length + b) : -1;
        }
        return around;
    }

    private int[][] nextDay(int[][] g, int isolated) {
        int m = g.length, n = g[0].length;
        int[][] next = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                next[r][c] = g[r][c] == 1 && find(r * n + c) == isolated ? -1 : g[r][c];
                if (g[r][c] != 0) continue;
                for (int region : regionsAround(g, r, c)) if (region >= 0 && region != isolated) next[r][c] = 1;
            }
        }
        return next;
    }

    private int find(int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
}
