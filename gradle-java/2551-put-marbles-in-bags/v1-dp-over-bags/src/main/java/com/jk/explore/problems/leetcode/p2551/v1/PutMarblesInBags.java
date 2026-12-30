package com.jk.explore.problems.leetcode.p2551.v1;

import java.util.Arrays;

public class PutMarblesInBags {

    public long putMarbles(int[] weights, int k) {
        return best(weights, k, 1) + best(weights, k, -1);
    }

    /** The largest score, with every weight multiplied by sign. */
    private long best(int[] w, int k, int sign) {
        int n = w.length;
        long none = Long.MIN_VALUE / 2;
        long[] prev = new long[n + 1];
        Arrays.fill(prev, none);
        prev[0] = 0;
        for (int b = 1; b <= k; b++) {
            long[] next = new long[n + 1];
            Arrays.fill(next, none);
            for (int j = b; j <= n; j++)
                for (int i = b - 1; i < j; i++) next[j] = Math.max(next[j], prev[i] + (long) sign * (w[i] + w[j - 1]));
            prev = next;
        }
        return prev[n];
    }
}
