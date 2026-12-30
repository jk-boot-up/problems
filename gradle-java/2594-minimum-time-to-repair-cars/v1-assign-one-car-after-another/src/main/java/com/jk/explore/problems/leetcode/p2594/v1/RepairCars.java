package com.jk.explore.problems.leetcode.p2594.v1;

import java.util.Comparator;
import java.util.PriorityQueue;

public class RepairCars {

    public long repairCars(int[] ranks, int cars) {
        PriorityQueue<long[]> next = new PriorityQueue<>(Comparator.comparingLong(a -> a[0])); // time, rank, cars
        for (int r : ranks) next.add(new long[]{r, r, 1});
        long time = 0;
        for (int i = 0; i < cars; i++) {
            long[] m = next.poll();
            time = m[0];
            m[2]++;
            m[0] = m[1] * m[2] * m[2];
            next.add(m);
        }
        return time;
    }
}
