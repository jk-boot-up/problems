package com.jk.explore.problems.leetcode.p0636.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class ExclusiveTime {

    public int[] exclusiveTime(int n, List<String> logs) {
        int[] time = new int[n];
        Deque<int[]> calls = new ArrayDeque<>();
        for (String line : logs) {
            String[] p = line.split(":");
            int id = Integer.parseInt(p[0]), t = Integer.parseInt(p[2]);
            if (p[1].equals("start")) calls.push(new int[]{id, t});
            else {
                int duration = t - calls.pop()[1] + 1;
                time[id] += duration;
                if (!calls.isEmpty()) time[calls.peek()[0]] -= duration;
            }
        }
        return time;
    }
}
