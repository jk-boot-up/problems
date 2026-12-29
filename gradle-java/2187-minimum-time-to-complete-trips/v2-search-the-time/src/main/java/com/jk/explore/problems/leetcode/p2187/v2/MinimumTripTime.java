package com.jk.explore.problems.leetcode.p2187.v2;

import java.util.*;

public class MinimumTripTime {

    public long minimumTime(int[] time, int totalTrips) {
        int fastest = Integer.MAX_VALUE;
        for (int t : time) fastest = Math.min(fastest, t);
        long lo = fastest, hi = (long) fastest * totalTrips;
        while (lo < hi) {
            long mid = (lo + hi) / 2, trips = 0;
            for (int t : time) trips += mid / t;
            if (trips >= totalTrips) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
