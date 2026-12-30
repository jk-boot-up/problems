package com.jk.explore.problems.leetcode.p0933.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class RecentCounter {

    private final List<Integer> times = new ArrayList<>();

    public int ping(int t) {
        times.add(t);
        int i = Collections.binarySearch(times, t - 3000);
        return times.size() - (i < 0 ? -i - 1 : i);
    }
}
