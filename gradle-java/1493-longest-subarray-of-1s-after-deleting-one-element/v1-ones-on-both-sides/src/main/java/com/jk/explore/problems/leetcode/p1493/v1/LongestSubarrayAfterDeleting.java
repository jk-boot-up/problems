package com.jk.explore.problems.leetcode.p1493.v1;

import java.util.*;

public class LongestSubarrayAfterDeleting {

    public int longestSubarray(int[] nums) {
        int n = nums.length, best = 0;
        int[] before = new int[n + 1], behind = new int[n + 1];
        for (int i = 0; i < n; i++) before[i + 1] = nums[i] == 1 ? before[i] + 1 : 0;
        for (int i = n - 1; i >= 0; i--) behind[i] = nums[i] == 1 ? behind[i + 1] + 1 : 0;
        for (int i = 0; i < n; i++) best = Math.max(best, before[i] + behind[i + 1]);
        return best;
    }
}
