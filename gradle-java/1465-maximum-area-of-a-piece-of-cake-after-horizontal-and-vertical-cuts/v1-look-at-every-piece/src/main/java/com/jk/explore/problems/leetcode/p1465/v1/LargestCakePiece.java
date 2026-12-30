package com.jk.explore.problems.leetcode.p1465.v1;

import java.util.Arrays;

public class LargestCakePiece {

    public int maxArea(int h, int w, int[] horizontalCuts, int[] verticalCuts) {
        int[] rows = edges(h, horizontalCuts), cols = edges(w, verticalCuts);
        long best = 0;
        for (int r = 1; r < rows.length; r++)
            for (int c = 1; c < cols.length; c++) best = Math.max(best, (long) (rows[r] - rows[r - 1]) * (cols[c] - cols[c - 1]));
        return (int) (best % 1_000_000_007);
    }

    private int[] edges(int size, int[] cuts) {
        int[] all = Arrays.copyOf(cuts, cuts.length + 2); // one 0 for the first edge
        all[cuts.length] = size;
        Arrays.sort(all);
        return all;
    }
}
