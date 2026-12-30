package com.jk.explore.problems.leetcode.p1235.v2;

import java.util.Arrays;
import java.util.Comparator;

public class JobScheduling {

    public int jobScheduling(int[] startTime, int[] endTime, int[] profit) {
        int n = profit.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingInt(i -> endTime[i]));
        int[] ends = new int[n], dp = new int[n + 1];
        for (int i = 0; i < n; i++) ends[i] = endTime[order[i]];
        for (int i = 1; i <= n; i++) {
            int job = order[i - 1], lo = 0, hi = i - 1;
            while (lo < hi) { // count jobs ending at or before this start
                int mid = (lo + hi) >>> 1;
                if (ends[mid] <= startTime[job]) lo = mid + 1;
                else hi = mid;
            }
            dp[i] = Math.max(dp[i - 1], dp[lo] + profit[job]);
        }
        return dp[n];
    }
}
