package com.jk.explore.problems.leetcode.p1838.v1;

import java.util.Arrays;

public class MostFrequentAfterIncrements {

    public int maxFrequency(int[] nums, int k) {
        Arrays.sort(nums);
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            long left = k;
            int j = i;
            while (j >= 0 && nums[i] - nums[j] <= left) left -= nums[i] - nums[j--];
            best = Math.max(best, i - j);
        }
        return best;
    }
}
