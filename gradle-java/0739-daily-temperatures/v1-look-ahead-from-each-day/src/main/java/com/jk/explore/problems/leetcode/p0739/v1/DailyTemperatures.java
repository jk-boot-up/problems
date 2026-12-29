package com.jk.explore.problems.leetcode.p0739.v1;

import java.util.*;

public class DailyTemperatures {

    public int[] dailyTemperatures(int[] temperatures) {
        int n = temperatures.length;
        int[] wait = new int[n];
        for (int day = 0; day < n; day++) {
            int next = day + 1;
            while (next < n && temperatures[next] <= temperatures[day]) next++;
            if (next < n) wait[day] = next - day;
        }
        return wait;
    }
}
