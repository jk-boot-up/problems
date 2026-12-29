package com.jk.explore.problems.leetcode.p0815.v1;

import java.util.*;

public class BusRoutes {

    public int numBusesToDestination(int[][] routes, int source, int target) {
        int far = routes.length + 1;
        MyHashMap<Integer, Integer> cost = new MyHashMap<>();
        cost.put(source, 0);
        for (boolean changed = true; changed; ) {
            changed = false;
            for (int[] route : routes) {
                int best = far;
                for (int stop : route) best = Math.min(best, cost.getOrDefault(stop, far));
                for (int stop : route) {
                    if (best + 1 < cost.getOrDefault(stop, far)) {
                        cost.put(stop, best + 1);
                        changed = true;
                    }
                }
            }
        }
        return cost.getOrDefault(target, -1);
    }
}
