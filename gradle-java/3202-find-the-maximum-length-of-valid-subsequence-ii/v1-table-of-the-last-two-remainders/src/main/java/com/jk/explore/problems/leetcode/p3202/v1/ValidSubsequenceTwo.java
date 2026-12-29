package com.jk.explore.problems.leetcode.p3202.v1;

import java.util.*;

public class ValidSubsequenceTwo {

    public int maximumLength(int[] nums, int k) {
        int[][] length = new int[k][k];
        int longest = 0;
        for (int num : nums) {
            int x = num % k;
            for (int a = 0; a < k; a++) {
                length[a][x] = length[x][a] + 1;
                longest = Math.max(longest, length[a][x]);
            }
        }
        return longest;
    }
}
