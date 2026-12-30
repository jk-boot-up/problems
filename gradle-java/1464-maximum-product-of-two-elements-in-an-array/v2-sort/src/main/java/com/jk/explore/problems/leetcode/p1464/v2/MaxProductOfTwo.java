package com.jk.explore.problems.leetcode.p1464.v2;

import java.util.Arrays;

public class MaxProductOfTwo {

    public int maxProduct(int[] nums) {
        Arrays.sort(nums);
        return (nums[nums.length - 1] - 1) * (nums[nums.length - 2] - 1);
    }
}
