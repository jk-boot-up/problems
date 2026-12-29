package com.jk.explore.problems.leetcode.p2401.v2;

import java.util.*;

public class LongestNiceSubarray {

    public int longestNiceSubarray(int[] nums) {
        int used = 0, from = 0, best = 0;
        for (int i = 0; i < nums.length; i++) {
            while ((used & nums[i]) != 0) used ^= nums[from++];
            used |= nums[i];
            best = Math.max(best, i - from + 1);
        }
        return best;
    }
}
