package com.jk.explore.problems.leetcode.p0956.v2;

import java.util.Arrays;

public class TallestBillboard {

    public int tallestBillboard(int[] rods) {
        int total = 0;
        for (int r : rods) total += r;
        int[] low = new int[total + 1];
        Arrays.fill(low, -1);
        low[0] = 0;
        for (int rod : rods) {
            int[] before = low.clone();
            for (int d = 0; d + rod <= total; d++) {
                if (before[d] < 0) continue;
                low[d + rod] = Math.max(low[d + rod], before[d]);
                int e = Math.abs(d - rod);
                low[e] = Math.max(low[e], before[d] + Math.min(d, rod));
            }
        }
        return low[0];
    }
}
