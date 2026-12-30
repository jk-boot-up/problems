package com.jk.explore.problems.leetcode.p2616.v1;

import java.util.Arrays;

public class MinimizeMaxPairDifference {

    public int minimizeMax(int[] nums, int p) {
        Arrays.sort(nums);
        int none = Integer.MAX_VALUE;
        int[] before = new int[p + 1], last = new int[p + 1];
        Arrays.fill(before, 1, p + 1, none);
        Arrays.fill(last, 1, p + 1, none);
        for (int i = 1; i < nums.length; i++) {
            int[] now = new int[p + 1];
            for (int j = 1; j <= p; j++) now[j] = Math.min(last[j], Math.max(nums[i] - nums[i - 1], before[j - 1]));
            before = last;
            last = now;
        }
        return last[p];
    }
}
