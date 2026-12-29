package com.jk.explore.problems.leetcode.p2141.v1;

import java.util.*;

public class MaxRunningTime {

    public long maxRunTime(int n, int[] batteries) {
        long lo = 0, hi = 0;
        for (int b : batteries) hi += b;
        hi /= n;
        while (lo < hi) {
            long mid = (lo + hi + 1) / 2, usable = 0;
            for (int b : batteries) usable += Math.min(b, mid);
            if (usable >= n * mid) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
}
