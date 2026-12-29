package com.jk.explore.problems.leetcode.p2419.v2;

import java.util.*;

public class LongestMaximumAnd {

    public int longestSubarray(int[] nums) {
        int max = 0, run = 0, best = 0;
        for (int x : nums) {
            if (x > max) {
                max = x;
                run = best = 0;
            }
            run = x == max ? run + 1 : 0;
            best = Math.max(best, run);
        }
        return best;
    }
}
