package com.jk.explore.problems.leetcode.p1679.v2;

import java.util.Arrays;

public class MaxKSumPairs {

    public int maxOperations(int[] nums, int k) {
        Arrays.sort(nums);
        int left = 0, right = nums.length - 1, pairs = 0;
        while (left < right) {
            int sum = nums[left] + nums[right];
            if (sum == k) pairs++;
            if (sum <= k) left++;
            if (sum >= k) right--;
        }
        return pairs;
    }
}
