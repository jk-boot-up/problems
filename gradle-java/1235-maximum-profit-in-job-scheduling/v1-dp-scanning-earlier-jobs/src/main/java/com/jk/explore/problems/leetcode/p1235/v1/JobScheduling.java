package com.jk.explore.problems.leetcode.p1235.v1;

import java.util.Arrays;
import java.util.Comparator;

public class JobScheduling {

    public int jobScheduling(int[] startTime, int[] endTime, int[] profit) {
        int n = profit.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingInt(i -> startTime[i]));
        int[] best = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int next = i + 1;
            while (next < n && startTime[order[next]] < endTime[order[i]]) next++;
            best[i] = Math.max(best[i + 1], profit[order[i]] + best[next]);
        }
        return best[0];
    }
}
