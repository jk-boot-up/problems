package com.jk.explore.problems.leetcode.p1438.v1;

import java.util.*;

public class LongestSubarrayWithinLimit {

    public int longestSubarray(int[] nums, int limit) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int low = nums[start], high = nums[start], end = start;
            while (end < nums.length) {
                low = Math.min(low, nums[end]);
                high = Math.max(high, nums[end]);
                if (high - low > limit) break;
                end++;
            }
            best = Math.max(best, end - start);
        }
        return best;
    }
}
