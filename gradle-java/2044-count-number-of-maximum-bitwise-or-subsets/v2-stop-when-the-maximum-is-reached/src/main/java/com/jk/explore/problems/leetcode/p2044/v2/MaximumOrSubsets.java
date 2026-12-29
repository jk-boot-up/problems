package com.jk.explore.problems.leetcode.p2044.v2;

import java.util.*;

public class MaximumOrSubsets {

    public int countMaxOrSubsets(int[] nums) {
        int max = 0;
        for (int x : nums) max |= x;
        return count(nums, 0, 0, max);
    }

    private int count(int[] nums, int i, int or, int max) {
        if (or == max) return 1 << nums.length - i;
        if (i == nums.length) return 0;
        return count(nums, i + 1, or, max) + count(nums, i + 1, or | nums[i], max);
    }
}
