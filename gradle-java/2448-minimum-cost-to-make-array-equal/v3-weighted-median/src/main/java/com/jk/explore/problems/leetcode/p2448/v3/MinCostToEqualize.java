package com.jk.explore.problems.leetcode.p2448.v3;

import java.util.Arrays;
import java.util.Comparator;

public class MinCostToEqualize {

    public long minCost(int[] nums, int[] cost) {
        Integer[] order = new Integer[nums.length];
        long weight = 0, left = 0, total = 0;
        for (int i = 0; i < order.length; i++) {
            order[i] = i;
            weight += cost[i];
        }
        Arrays.sort(order, Comparator.comparingInt(i -> nums[i]));
        int target = 0;
        for (int i : order) {
            left += cost[i];
            if (2 * left >= weight) {
                target = nums[i];
                break;
            }
        }
        for (int i = 0; i < nums.length; i++) total += (long) Math.abs(nums[i] - target) * cost[i];
        return total;
    }
}
