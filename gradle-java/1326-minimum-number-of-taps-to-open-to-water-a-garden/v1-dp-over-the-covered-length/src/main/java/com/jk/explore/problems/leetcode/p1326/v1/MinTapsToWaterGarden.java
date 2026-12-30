package com.jk.explore.problems.leetcode.p1326.v1;

import java.util.Arrays;

public class MinTapsToWaterGarden {

    public int minTaps(int n, int[] ranges) {
        int[] dp = new int[n + 1];
        Arrays.fill(dp, n + 2);
        dp[0] = 0;
        for (int i = 0; i <= n; i++) {
            int l = Math.max(0, i - ranges[i]), r = Math.min(n, i + ranges[i]);
            for (int x = l + 1; x <= r; x++) dp[x] = Math.min(dp[x], dp[l] + 1);
        }
        return dp[n] > n + 1 ? -1 : dp[n];
    }
}
