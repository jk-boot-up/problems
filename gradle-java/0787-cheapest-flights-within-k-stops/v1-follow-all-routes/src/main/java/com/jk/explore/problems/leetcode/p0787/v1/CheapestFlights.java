package com.jk.explore.problems.leetcode.p0787.v1;

import java.util.*;

public class CheapestFlights {

    public int findCheapestPrice(int n, int[][] flights, int src, int dst, int k) {
        long price = cheapest(flights, src, dst, k + 1);
        return price >= Integer.MAX_VALUE ? -1 : (int) price;
    }

    private long cheapest(int[][] flights, int city, int dst, int left) {
        if (city == dst) return 0;
        long best = Integer.MAX_VALUE;
        if (left == 0) return best;
        for (int[] f : flights) if (f[0] == city) best = Math.min(best, f[2] + cheapest(flights, f[1], dst, left - 1));
        return best;
    }
}
