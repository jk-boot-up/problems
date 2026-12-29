package com.jk.explore.problems.leetcode.p3105.v1;

import java.util.*;

public class LongestMonotonicSubarray {

    public int longestMonotonicSubarray(int[] nums) {
        int best = 1;
        for (int i = 0; i < nums.length; i++) {
            int up = i + 1, down = i + 1;
            while (up < nums.length && nums[up] > nums[up - 1]) up++;
            while (down < nums.length && nums[down] < nums[down - 1]) down++;
            best = Math.max(best, Math.max(up, down) - i);
        }
        return best;
    }
}
