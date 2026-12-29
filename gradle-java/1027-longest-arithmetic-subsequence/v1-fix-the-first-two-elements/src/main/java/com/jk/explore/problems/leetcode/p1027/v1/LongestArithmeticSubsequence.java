package com.jk.explore.problems.leetcode.p1027.v1;

import java.util.*;

public class LongestArithmeticSubsequence {

    public int longestArithSeqLength(int[] nums) {
        int best = 2;
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length; j++) {
                int d = nums[j] - nums[i], expected = nums[j] + d, length = 2;
                for (int k = j + 1; k < nums.length; k++) {
                    if (nums[k] != expected) continue;
                    expected += d;
                    length++;
                }
                best = Math.max(best, length);
            }
        }
        return best;
    }
}
