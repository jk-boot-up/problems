package com.jk.explore.problems.leetcode.p2365.v2;

import java.util.*;

public class TaskSchedulerInOrder {

    public long taskSchedulerII(int[] tasks, int space) {
        MyHashMap<Integer, Long> last = new MyHashMap<>();
        long day = 0;
        for (int t : tasks) {
            day++;
            Long before = last.get(t);
            if (before != null) day = Math.max(day, before + space + 1);
            last.put(t, day);
        }
        return day;
    }
}
