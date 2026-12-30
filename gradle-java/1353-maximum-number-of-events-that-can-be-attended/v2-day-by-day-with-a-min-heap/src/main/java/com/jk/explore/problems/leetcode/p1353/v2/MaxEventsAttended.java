package com.jk.explore.problems.leetcode.p1353.v2;

import java.util.Arrays;
import java.util.Comparator;
import java.util.PriorityQueue;

public class MaxEventsAttended {

    public int maxEvents(int[][] events) {
        int[][] e = events.clone();
        Arrays.sort(e, Comparator.comparingInt(x -> x[0]));
        PriorityQueue<Integer> ends = new PriorityQueue<>();
        int attended = 0, i = 0, day = 0;
        while (i < e.length || !ends.isEmpty()) {
            if (ends.isEmpty()) day = Math.max(day, e[i][0]);
            while (i < e.length && e[i][0] <= day) ends.add(e[i++][1]);
            while (!ends.isEmpty() && ends.peek() < day) ends.poll();
            if (!ends.isEmpty()) {
                ends.poll();
                attended++;
                day++;
            }
        }
        return attended;
    }
}
