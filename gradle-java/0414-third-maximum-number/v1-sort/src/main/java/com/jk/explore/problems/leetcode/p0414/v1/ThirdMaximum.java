package com.jk.explore.problems.leetcode.p0414.v1;

import java.util.Arrays;

public class ThirdMaximum {

    public int thirdMax(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length, different = 1;
        for (int i = n - 2; i >= 0; i--)
            if (nums[i] != nums[i + 1] && ++different == 3) return nums[i];
        return nums[n - 1];
    }
}
