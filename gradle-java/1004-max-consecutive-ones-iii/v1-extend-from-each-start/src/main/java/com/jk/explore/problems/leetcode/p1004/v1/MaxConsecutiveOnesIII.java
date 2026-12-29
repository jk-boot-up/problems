package com.jk.explore.problems.leetcode.p1004.v1;

import java.util.*;

public class MaxConsecutiveOnesIII {

    public int longestOnes(int[] nums, int k) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {
            int zeros = 0, end = start;
            while (end < nums.length && zeros + 1 - nums[end] <= k) zeros += 1 - nums[end++];
            best = Math.max(best, end - start);
        }
        return best;
    }
}
