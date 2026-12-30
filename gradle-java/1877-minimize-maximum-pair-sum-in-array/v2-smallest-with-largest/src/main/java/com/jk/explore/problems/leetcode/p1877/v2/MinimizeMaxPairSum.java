package com.jk.explore.problems.leetcode.p1877.v2;

import java.util.Arrays;

public class MinimizeMaxPairSum {

    public int minPairSum(int[] nums) {
        Arrays.sort(nums);
        int worst = 0;
        for (int i = 0, j = nums.length - 1; i < j; i++, j--) worst = Math.max(worst, nums[i] + nums[j]);
        return worst;
    }
}
