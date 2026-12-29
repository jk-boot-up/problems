package com.jk.explore.problems.leetcode.p0840.v2;

import java.util.*;

public class MagicSquares {

    private static final String CYCLE = "8167294381672943", BACKWARDS = "3492761834927618";
    private static final int[][] RING = {{0, 0}, {0, 1}, {0, 2}, {1, 2}, {2, 2}, {2, 1}, {2, 0}, {1, 0}};

    public int numMagicSquaresInside(int[][] grid) {
        int count = 0;
        for (int r = 0; r + 2 < grid.length; r++) {
            for (int c = 0; c + 2 < grid[0].length; c++) {
                if (grid[r + 1][c + 1] != 5 || grid[r][c] % 2 == 1) continue;
                StringBuilder ring = new StringBuilder();
                for (int[] d : RING) ring.append(grid[r + d[0]][c + d[1]]);
                if (ring.length() == 8 && (CYCLE.contains(ring) || BACKWARDS.contains(ring))) count++;
            }
        }
        return count;
    }
}
