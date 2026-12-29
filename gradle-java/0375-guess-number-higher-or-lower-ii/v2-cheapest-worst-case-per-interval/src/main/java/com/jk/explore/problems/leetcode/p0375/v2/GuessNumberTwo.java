package com.jk.explore.problems.leetcode.p0375.v2;

import java.util.*;

public class GuessNumberTwo {

    public int getMoneyAmount(int n) {
        int[][] cost = new int[n + 2][n + 2];
        for (int lo = n - 1; lo > 0; lo--) {
            for (int hi = lo + 1; hi <= n; hi++) {
                cost[lo][hi] = Integer.MAX_VALUE;
                for (int x = lo; x < hi; x++) cost[lo][hi] = Math.min(cost[lo][hi], x + Math.max(cost[lo][x - 1], cost[x + 1][hi]));
            }
        }
        return cost[1][n];
    }
}
