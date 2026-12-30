package com.jk.explore.problems.leetcode.p0031.v1;

import java.util.Arrays;

public class NextPermutation {

    public void nextPermutation(int[] nums) {
        for (int i = nums.length - 2; i >= 0; i--) {
            int best = -1;
            for (int j = i + 1; j < nums.length; j++)
                if (nums[j] > nums[i] && (best < 0 || nums[j] < nums[best])) best = j;
            if (best < 0) continue;
            int t = nums[i];
            nums[i] = nums[best];
            nums[best] = t;
            Arrays.sort(nums, i + 1, nums.length);
            return;
        }
        Arrays.sort(nums);
    }
}
