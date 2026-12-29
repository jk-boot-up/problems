package com.jk.explore.problems.leetcode.p1802.v2;

import java.util.*;

public class BoundedArrayMaximum {

    public int maxValue(int n, int index, int maxSum) {
        int lo = 1, hi = maxSum;
        while (lo < hi) {
            int v = hi - (hi - lo) / 2;
            if (v + side(v, index) + side(v, n - 1 - index) <= maxSum) lo = v;
            else hi = v - 1;
        }
        return lo;
    }

    private long side(long peak, long length) {
        long falling = Math.min(peak - 1, length);
        return falling * (peak - 1 + peak - falling) / 2 + (length - falling);
    }
}
