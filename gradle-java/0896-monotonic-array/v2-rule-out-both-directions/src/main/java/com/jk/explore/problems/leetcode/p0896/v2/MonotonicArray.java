package com.jk.explore.problems.leetcode.p0896.v2;

import java.util.*;

public class MonotonicArray {

    public boolean isMonotonic(int[] nums) {
        boolean rises = false, falls = false;
        for (int i = 1; i < nums.length; i++) {
            rises |= nums[i] > nums[i - 1];
            falls |= nums[i] < nums[i - 1];
        }
        return !(rises && falls);
    }
}
