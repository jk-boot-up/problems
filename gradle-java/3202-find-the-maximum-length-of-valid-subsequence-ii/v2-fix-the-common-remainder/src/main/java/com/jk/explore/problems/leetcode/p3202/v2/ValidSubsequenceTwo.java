package com.jk.explore.problems.leetcode.p3202.v2;

import java.util.*;

public class ValidSubsequenceTwo {

    public int maximumLength(int[] nums, int k) {
        int longest = 0;
        for (int r = 0; r < k; r++) {
            int[] best = new int[k];
            for (int num : nums) {
                int x = num % k;
                best[x] = best[(r - x + k) % k] + 1;
                longest = Math.max(longest, best[x]);
            }
        }
        return longest;
    }
}
