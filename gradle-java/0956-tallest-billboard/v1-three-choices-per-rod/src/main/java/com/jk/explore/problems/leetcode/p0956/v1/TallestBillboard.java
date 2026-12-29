package com.jk.explore.problems.leetcode.p0956.v1;

import java.util.*;

public class TallestBillboard {

    private int best;

    public int tallestBillboard(int[] rods) {
        int total = 0;
        for (int r : rods) total += r;
        best = 0;
        place(rods, 0, 0, 0, total);
        return best;
    }

    private void place(int[] rods, int i, int left, int right, int rest) {
        if (left == right) best = Math.max(best, left);
        if (i == rods.length || left + right + rest <= 2 * best) return;
        rest -= rods[i];
        place(rods, i + 1, left + rods[i], right, rest);
        place(rods, i + 1, left, right + rods[i], rest);
        place(rods, i + 1, left, right, rest);
    }
}
