package com.jk.explore.problems.leetcode.p0729.v2;

import java.util.Map;
import java.util.TreeMap;

public class MyCalendar {

    private final TreeMap<Integer, Integer> events = new TreeMap<>();

    public boolean book(int startTime, int endTime) {
        Map.Entry<Integer, Integer> before = events.floorEntry(startTime);
        Integer after = events.ceilingKey(startTime);
        if (before != null && before.getValue() > startTime || after != null && after < endTime) return false;
        events.put(startTime, endTime);
        return true;
    }
}
