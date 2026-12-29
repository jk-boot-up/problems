package com.jk.explore.problems.leetcode.p0983.v2;

import java.util.*;

public class MinCostForTickets {

    public int mincostTickets(int[] days, int[] costs) {
        int[] length = {1, 7, 30}, from = new int[3], dp = new int[days.length + 1];
        for (int i = 1; i <= days.length; i++) {
            dp[i] = Integer.MAX_VALUE;
            for (int k = 0; k < 3; k++) {
                while (days[from[k]] <= days[i - 1] - length[k]) from[k]++;
                dp[i] = Math.min(dp[i], dp[from[k]] + costs[k]);
            }
        }
        return dp[days.length];
    }
}
