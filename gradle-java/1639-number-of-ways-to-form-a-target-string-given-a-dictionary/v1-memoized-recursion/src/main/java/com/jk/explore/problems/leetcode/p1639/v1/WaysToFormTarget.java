package com.jk.explore.problems.leetcode.p1639.v1;

import java.util.Arrays;

public class WaysToFormTarget {

    private int[][] count;
    private long[][] memo;
    private String target;

    public int numWays(String[] words, String target) {
        int length = words[0].length();
        this.target = target;
        count = new int[length][26];
        for (String w : words) for (int c = 0; c < length; c++) count[c][w.charAt(c) - 'a']++;
        memo = new long[target.length()][length];
        for (long[] row : memo) Arrays.fill(row, -1);
        return (int) ways(0, 0);
    }

    private long ways(int j, int column) {
        if (j == target.length()) return 1;
        if (count.length - column < target.length() - j) return 0;
        if (memo[j][column] >= 0) return memo[j][column];
        long use = count[column][target.charAt(j) - 'a'], sum = ways(j, column + 1);
        if (use > 0) sum += use * ways(j + 1, column + 1);
        return memo[j][column] = sum % 1_000_000_007;
    }
}
