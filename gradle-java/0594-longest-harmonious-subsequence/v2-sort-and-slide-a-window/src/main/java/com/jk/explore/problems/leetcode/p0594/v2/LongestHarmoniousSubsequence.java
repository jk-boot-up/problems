package com.jk.explore.problems.leetcode.p0594.v2;

import java.util.Arrays;

public class LongestHarmoniousSubsequence {

    public int findLHS(int[] nums) {
        Arrays.sort(nums);
        int best = 0;
        for (int left = 0, right = 0; right < nums.length; right++) {
            while (nums[right] - nums[left] > 1) left++;
            if (nums[right] - nums[left] == 1) best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
