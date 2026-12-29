package com.jk.explore.problems.leetcode.p1863.v1;

import java.util.*;

public class SubsetXorTotals {

    public int subsetXORSum(int[] nums) {
        return sum(nums, 0, 0);
    }

    private int sum(int[] nums, int i, int xor) {
        if (i == nums.length) return xor;
        return sum(nums, i + 1, xor) + sum(nums, i + 1, xor ^ nums[i]);
    }
}
