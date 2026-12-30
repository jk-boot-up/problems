package com.jk.explore.problems.leetcode.p1438.v2;

import java.util.TreeMap;

public class LongestSubarrayWithinLimit {

    public int longestSubarray(int[] nums, int limit) {
        TreeMap<Integer, Integer> window = new TreeMap<>();
        int left = 0, best = 0;
        for (int right = 0; right < nums.length; right++) {
            window.merge(nums[right], 1, Integer::sum);
            while (window.lastKey() - window.firstKey() > limit)
                window.computeIfPresent(nums[left++], (key, count) -> count == 1 ? null : count - 1);
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
