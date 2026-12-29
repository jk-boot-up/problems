package com.jk.explore.problems.leetcode.p0486.v1;

import java.util.*;

public class PredictTheWinner {

    public boolean predictTheWinner(int[] nums) {
        return lead(nums, 0, nums.length - 1) >= 0;
    }

    private int lead(int[] nums, int i, int j) {
        if (i == j) return nums[i];
        return Math.max(nums[i] - lead(nums, i + 1, j), nums[j] - lead(nums, i, j - 1));
    }
}
