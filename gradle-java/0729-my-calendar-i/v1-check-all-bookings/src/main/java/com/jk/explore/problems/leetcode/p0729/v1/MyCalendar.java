package com.jk.explore.problems.leetcode.p0729.v1;

import java.util.ArrayList;
import java.util.List;

public class MyCalendar {

    private final List<int[]> events = new ArrayList<>();

    public boolean book(int startTime, int endTime) {
        for (int[] e : events) if (startTime < e[1] && e[0] < endTime) return false;
        events.add(new int[]{startTime, endTime});
        return true;
    }
}
