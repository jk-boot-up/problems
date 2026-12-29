package com.jk.explore.problems.leetcode.p2594.v2;

import java.util.*;

public class RepairCars {

    public long repairCars(int[] ranks, int cars) {
        long lo = 1, hi = (long) ranks[0] * cars * cars;
        while (lo < hi) {
            long time = (lo + hi) / 2, repaired = 0;
            for (int r : ranks) repaired += (long) Math.sqrt((double) (time / r));
            if (repaired >= cars) hi = time;
            else lo = time + 1;
        }
        return lo;
    }
}
