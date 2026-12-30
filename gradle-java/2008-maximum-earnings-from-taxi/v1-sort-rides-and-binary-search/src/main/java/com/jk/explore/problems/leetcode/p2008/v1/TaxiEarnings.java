package com.jk.explore.problems.leetcode.p2008.v1;

import java.util.Arrays;
import java.util.Comparator;

public class TaxiEarnings {

    public long maxTaxiEarnings(int n, int[][] rides) {
        int[][] r = rides.clone();
        Arrays.sort(r, Comparator.comparingInt(x -> x[1]));
        long[] best = new long[r.length + 1];
        for (int i = 0; i < r.length; i++) {
            int lo = 0, hi = i;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (r[mid][1] <= r[i][0]) lo = mid + 1;
                else hi = mid;
            }
            best[i + 1] = Math.max(best[i], best[lo] + r[i][1] - r[i][0] + r[i][2]);
        }
        return best[r.length];
    }
}
