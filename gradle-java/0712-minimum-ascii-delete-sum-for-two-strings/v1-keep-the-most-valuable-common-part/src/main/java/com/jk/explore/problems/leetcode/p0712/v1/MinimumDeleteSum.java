package com.jk.explore.problems.leetcode.p0712.v1;

import java.util.*;

public class MinimumDeleteSum {

    public int minimumDeleteSum(String s1, String s2) {
        int m = s1.length(), n = s2.length();
        int[][] keep = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                keep[i][j] = Math.max(keep[i - 1][j], keep[i][j - 1]);
                if (s1.charAt(i - 1) == s2.charAt(j - 1))
                    keep[i][j] = Math.max(keep[i][j], keep[i - 1][j - 1] + s1.charAt(i - 1));
            }
        }
        return s1.chars().sum() + s2.chars().sum() - 2 * keep[m][n];
    }
}
