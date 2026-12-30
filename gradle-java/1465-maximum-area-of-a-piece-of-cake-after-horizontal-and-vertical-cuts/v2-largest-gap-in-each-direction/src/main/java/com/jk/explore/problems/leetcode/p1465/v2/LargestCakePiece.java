package com.jk.explore.problems.leetcode.p1465.v2;

import java.util.Arrays;

public class LargestCakePiece {

    public int maxArea(int h, int w, int[] horizontalCuts, int[] verticalCuts) {
        return (int) ((long) widest(h, horizontalCuts) * widest(w, verticalCuts) % 1_000_000_007);
    }

    private int widest(int size, int[] cuts) {
        int[] sorted = cuts.clone();
        Arrays.sort(sorted);
        int best = size - sorted[sorted.length - 1], before = 0;
        for (int cut : sorted) {
            best = Math.max(best, cut - before);
            before = cut;
        }
        return best;
    }
}
