package com.jk.explore.problems.leetcode.p0795.v3;

import java.util.*;

public class BoundedMaximum {

    public int numSubarrayBoundedMax(int[] nums, int left, int right) {
        int total = 0, tooLarge = -1, enough = -1;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] > right) tooLarge = i;
            if (nums[i] >= left) enough = i;
            total += enough - tooLarge;
        }
        return total;
    }
}
