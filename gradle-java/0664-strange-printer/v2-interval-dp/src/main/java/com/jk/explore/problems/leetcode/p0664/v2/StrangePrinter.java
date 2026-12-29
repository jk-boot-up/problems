package com.jk.explore.problems.leetcode.p0664.v2;

import java.util.*;

public class StrangePrinter {

    public int strangePrinter(String s) {
        int n = s.length();
        int[][] dp = new int[n + 1][n + 1]; // dp[i][j]: turns for s[i, j)
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i + 1; j <= n; j++) {
                dp[i][j] = 1 + dp[i + 1][j];
                for (int k = i + 1; k < j; k++)
                    if (s.charAt(k) == s.charAt(i)) dp[i][j] = Math.min(dp[i][j], dp[i][k] + dp[k + 1][j]);
            }
        }
        return dp[0][n];
    }
}
