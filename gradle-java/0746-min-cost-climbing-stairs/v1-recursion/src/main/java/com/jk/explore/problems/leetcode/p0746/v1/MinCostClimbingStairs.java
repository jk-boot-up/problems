package com.jk.explore.problems.leetcode.p0746.v1;

import java.util.*;

public class MinCostClimbingStairs {

    public int minCostClimbingStairs(int[] cost) {
        return reach(cost, cost.length);
    }

    private int reach(int[] cost, int step) {
        if (step < 2) return 0;
        return Math.min(reach(cost, step - 1) + cost[step - 1], reach(cost, step - 2) + cost[step - 2]);
    }
}
