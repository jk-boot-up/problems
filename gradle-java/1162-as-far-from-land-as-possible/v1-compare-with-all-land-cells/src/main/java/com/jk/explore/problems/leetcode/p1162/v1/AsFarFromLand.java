package com.jk.explore.problems.leetcode.p1162.v1;

import java.util.ArrayList;
import java.util.List;

public class AsFarFromLand {

    public int maxDistance(int[][] grid) {
        List<int[]> land = new ArrayList<>();
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid.length; c++) if (grid[r][c] == 1) land.add(new int[]{r, c});
        if (land.isEmpty()) return -1;
        int best = -1;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid.length; c++) {
                if (grid[r][c] == 1) continue;
                int nearest = Integer.MAX_VALUE;
                for (int[] cell : land) nearest = Math.min(nearest, Math.abs(cell[0] - r) + Math.abs(cell[1] - c));
                best = Math.max(best, nearest);
            }
        }
        return best;
    }
}
