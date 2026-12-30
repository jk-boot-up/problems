package com.jk.explore.problems.leetcode.p2187.v1;

import java.util.Comparator;
import java.util.PriorityQueue;

public class MinimumTripTime {

    public long minimumTime(int[] time, int totalTrips) {
        PriorityQueue<long[]> ends = new PriorityQueue<>(Comparator.comparingLong(b -> b[0])); // end, duration
        for (int t : time) ends.add(new long[]{t, t});
        long now = 0;
        for (int trip = 0; trip < totalTrips; trip++) {
            long[] bus = ends.poll();
            now = bus[0];
            bus[0] += bus[1];
            ends.add(bus);
        }
        return now;
    }
}
