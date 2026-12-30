package com.jk.explore.problems.leetcode.p2008.v2;

import java.util.ArrayList;
import java.util.List;

public class TaxiEarnings {

    public long maxTaxiEarnings(int n, int[][] rides) {
        List<List<int[]>> ending = new ArrayList<>();
        for (int p = 0; p <= n; p++) ending.add(new ArrayList<>());
        for (int[] r : rides) ending.get(r[1]).add(r);
        long[] best = new long[n + 1];
        for (int p = 1; p <= n; p++) {
            best[p] = best[p - 1];
            for (int[] r : ending.get(p)) best[p] = Math.max(best[p], best[r[0]] + p - r[0] + r[2]);
        }
        return best[n];
    }
}
