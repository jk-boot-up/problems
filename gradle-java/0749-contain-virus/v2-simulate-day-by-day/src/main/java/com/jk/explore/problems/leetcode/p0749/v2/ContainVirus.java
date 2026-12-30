package com.jk.explore.problems.leetcode.p0749.v2;

import java.util.ArrayList;
import java.util.List;

public class ContainVirus {

    public int containVirus(int[][] isInfected) {
        int[][] g = new int[isInfected.length][];
        for (int r = 0; r < g.length; r++) g[r] = isInfected[r].clone();
        for (int total = 0; ; ) {
            List<Region> regions = new ArrayList<>();
            boolean[][] seen = new boolean[g.length][g[0].length];
            int[][] stamp = new int[g.length][g[0].length];
            for (int r = 0; r < g.length; r++) {
                for (int c = 0; c < g[0].length; c++) {
                    if (g[r][c] != 1 || seen[r][c]) continue;
                    Region region = new Region();
                    regions.add(region);
                    explore(g, r, c, seen, stamp, regions.size(), region);
                }
            }
            Region worst = null;
            for (Region x : regions) if (worst == null || x.threatened.size() > worst.threatened.size()) worst = x;
            if (worst == null || worst.threatened.isEmpty()) return total;
            total += worst.walls;
            for (int[] p : worst.cells) g[p[0]][p[1]] = -1;
            for (Region x : regions) if (x != worst) for (int[] p : x.threatened) g[p[0]][p[1]] = 1;
        }
    }

    private static class Region {
        final List<int[]> cells = new ArrayList<>(), threatened = new ArrayList<>();
        int walls;
    }

    private void explore(int[][] g, int r, int c, boolean[][] seen, int[][] stamp, int id, Region region) {
        if (r < 0 || c < 0 || r == g.length || c == g[0].length || g[r][c] == -1) return;
        if (g[r][c] == 0) {
            region.walls++;
            if (stamp[r][c] != id) region.threatened.add(new int[]{r, c});
            stamp[r][c] = id;
            return;
        }
        if (seen[r][c]) return;
        seen[r][c] = true;
        region.cells.add(new int[]{r, c});
        explore(g, r + 1, c, seen, stamp, id, region);
        explore(g, r - 1, c, seen, stamp, id, region);
        explore(g, r, c + 1, seen, stamp, id, region);
        explore(g, r, c - 1, seen, stamp, id, region);
    }
}
