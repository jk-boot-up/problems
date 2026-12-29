package com.jk.explore.problems.leetcode.p2598.v1;

import java.util.*;

public class MaximumMex {

    public int findSmallestInteger(int[] nums, int value) {
        boolean[] used = new boolean[nums.length];
        for (int mex = 0; ; mex++) {
            int i = 0;
            while (i < nums.length && (used[i] || Math.floorMod(nums[i] - mex, value) != 0)) i++;
            if (i == nums.length) return mex;
            used[i] = true;
        }
    }
}
