package com.jk.explore.problems.leetcode.p0933.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class RecentCounter {

    private final Deque<Integer> pings = new ArrayDeque<>();

    public int ping(int t) {
        pings.addLast(t);
        while (pings.peekFirst() < t - 3000) pings.pollFirst();
        return pings.size();
    }
}
