package com.jk.explore.problems.leetcode.p0698.v1;

import java.util.Arrays;

public class PartitionKSubsets {

    public boolean canPartitionKSubsets(int[] nums, int k) {
        int sum = 0;
        for (int x : nums) sum += x;
        if (sum % k != 0) return false;
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        return place(sorted, sorted.length - 1, new int[k], sum / k);
    }

    private boolean place(int[] nums, int i, int[] bucket, int target) {
        if (i < 0) return true;
        for (int b = 0; b < bucket.length; b++) {
            if (bucket[b] + nums[i] > target || b > 0 && bucket[b] == bucket[b - 1]) continue;
            bucket[b] += nums[i];
            if (place(nums, i - 1, bucket, target)) return true;
            bucket[b] -= nums[i];
        }
        return false;
    }
}
