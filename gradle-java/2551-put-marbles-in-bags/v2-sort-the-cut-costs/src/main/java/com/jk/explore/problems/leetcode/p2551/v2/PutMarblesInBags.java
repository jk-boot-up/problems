package com.jk.explore.problems.leetcode.p2551.v2;

import java.util.Arrays;

public class PutMarblesInBags {

    public long putMarbles(int[] weights, int k) {
        int cuts = weights.length - 1;
        int[] cost = new int[cuts];
        for (int i = 0; i < cuts; i++) cost[i] = weights[i] + weights[i + 1];
        Arrays.sort(cost);
        long difference = 0;
        for (int i = 0; i < k - 1; i++) difference += cost[cuts - 1 - i] - cost[i];
        return difference;
    }
}
