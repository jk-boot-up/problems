package com.jk.explore.problems.leetcode.p1027.v2;

import java.util.*;

public class LongestArithmeticSubsequence {

    public int longestArithSeqLength(int[] nums) {
        int[][] length = new int[nums.length][1001]; // sequence length minus 1
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            for (int j = 0; j < i; j++) {
                int d = nums[i] - nums[j] + 500;
                length[i][d] = Math.max(length[i][d], length[j][d] + 1);
                best = Math.max(best, length[i][d]);
            }
        }
        return best + 1;
    }
}
