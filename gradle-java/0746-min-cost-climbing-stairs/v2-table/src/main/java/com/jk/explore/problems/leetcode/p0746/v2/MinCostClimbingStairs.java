package com.jk.explore.problems.leetcode.p0746.v2;

import java.util.*;

public class MinCostClimbingStairs {

    public int minCostClimbingStairs(int[] cost) {
        int[] reach = new int[cost.length + 1];
        for (int i = 2; i <= cost.length; i++)
            reach[i] = Math.min(reach[i - 1] + cost[i - 1], reach[i - 2] + cost[i - 2]);
        return reach[cost.length];
    }
}
