package com.jk.explore.problems.leetcode.p0636.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class ExclusiveTime {

    public int[] exclusiveTime(int n, List<String> logs) {
        int[] time = new int[n];
        Deque<Integer> stack = new ArrayDeque<>();
        int from = 0;
        for (String line : logs) {
            String[] p = line.split(":");
            int id = Integer.parseInt(p[0]), t = Integer.parseInt(p[2]);
            if (p[1].equals("start")) {
                if (!stack.isEmpty()) time[stack.peek()] += t - from;
                stack.push(id);
                from = t;
            } else {
                time[stack.pop()] += t - from + 1;
                from = t + 1;
            }
        }
        return time;
    }
}
