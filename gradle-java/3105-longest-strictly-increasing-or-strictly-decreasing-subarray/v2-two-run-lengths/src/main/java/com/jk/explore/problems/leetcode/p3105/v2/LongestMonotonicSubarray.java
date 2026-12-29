package com.jk.explore.problems.leetcode.p3105.v2;

import java.util.*;

public class LongestMonotonicSubarray {

    public int longestMonotonicSubarray(int[] nums) {
        int up = 1, down = 1, best = 1;
        for (int i = 1; i < nums.length; i++) {
            up = nums[i] > nums[i - 1] ? up + 1 : 1;
            down = nums[i] < nums[i - 1] ? down + 1 : 1;
            best = Math.max(best, Math.max(up, down));
        }
        return best;
    }
}
