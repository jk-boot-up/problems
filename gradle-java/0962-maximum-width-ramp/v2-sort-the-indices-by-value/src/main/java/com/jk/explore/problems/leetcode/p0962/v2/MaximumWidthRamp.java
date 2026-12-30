package com.jk.explore.problems.leetcode.p0962.v2;

import java.util.Arrays;
import java.util.Comparator;

public class MaximumWidthRamp {

    public int maxWidthRamp(int[] nums) {
        Integer[] order = new Integer[nums.length];
        for (int i = 0; i < order.length; i++) order[i] = i;
        Arrays.sort(order, Comparator.comparingInt(i -> nums[i]));
        int best = 0, first = nums.length;
        for (int j : order) {
            best = Math.max(best, j - first);
            first = Math.min(first, j);
        }
        return best;
    }
}
