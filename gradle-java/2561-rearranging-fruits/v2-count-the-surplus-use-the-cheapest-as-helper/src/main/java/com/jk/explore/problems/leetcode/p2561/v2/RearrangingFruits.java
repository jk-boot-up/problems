package com.jk.explore.problems.leetcode.p2561.v2;

import java.util.Map;
import java.util.TreeMap;

public class RearrangingFruits {

    public long minCost(int[] basket1, int[] basket2) {
        TreeMap<Integer, Integer> surplus = new TreeMap<>();
        for (int x : basket1) surplus.merge(x, 1, Integer::sum);
        for (int x : basket2) surplus.merge(x, -1, Integer::sum);
        long moving = 0;
        for (int n : surplus.values()) {
            if (n % 2 != 0) return -1;
            moving += Math.abs(n) / 2;
        }
        long swaps = moving / 2, cost = 0;
        int cheapest = surplus.firstKey();
        for (Map.Entry<Integer, Integer> e : surplus.entrySet()) {
            long now = Math.min(swaps, Math.abs(e.getValue()) / 2);
            cost += now * Math.min(e.getKey(), 2 * cheapest);
            swaps -= now;
        }
        return cost;
    }
}
