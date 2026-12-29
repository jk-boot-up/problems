package com.jk.explore.problems.leetcode.p0474.v1;

import java.util.*;

public class OnesAndZeroes {

    private int[][] weight;
    private Integer[][][] memo;

    public int findMaxForm(String[] strs, int m, int n) {
        weight = new int[strs.length][2];
        for (int i = 0; i < strs.length; i++) for (char c : strs[i].toCharArray()) weight[i][c - '0']++;
        memo = new Integer[strs.length][m + 1][n + 1];
        return best(0, m, n);
    }

    private int best(int i, int zeros, int ones) {
        if (i == weight.length) return 0;
        if (memo[i][zeros][ones] != null) return memo[i][zeros][ones];
        int result = best(i + 1, zeros, ones);
        if (weight[i][0] <= zeros && weight[i][1] <= ones)
            result = Math.max(result, 1 + best(i + 1, zeros - weight[i][0], ones - weight[i][1]));
        return memo[i][zeros][ones] = result;
    }
}
