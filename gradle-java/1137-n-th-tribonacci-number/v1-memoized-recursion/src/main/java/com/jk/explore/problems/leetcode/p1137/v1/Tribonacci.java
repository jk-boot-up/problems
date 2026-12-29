package com.jk.explore.problems.leetcode.p1137.v1;

import java.util.*;

public class Tribonacci {

    public int tribonacci(int n) {
        return value(n, new int[n + 1]);
    }

    private int value(int n, int[] memo) {
        if (n < 2) return n;
        if (n == 2) return 1;
        if (memo[n] == 0) memo[n] = value(n - 1, memo) + value(n - 2, memo) + value(n - 3, memo);
        return memo[n];
    }
}
