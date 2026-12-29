package com.jk.explore.problems.leetcode.p2401.v1;

import java.util.*;

public class LongestNiceSubarray {

    public int longestNiceSubarray(int[] nums) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            int used = 0, j = i;
            while (j < nums.length && (used & nums[j]) == 0) used |= nums[j++];
            best = Math.max(best, j - i);
        }
        return best;
    }
}
