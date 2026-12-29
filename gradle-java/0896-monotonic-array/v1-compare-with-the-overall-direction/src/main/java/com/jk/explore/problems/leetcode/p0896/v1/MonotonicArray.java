package com.jk.explore.problems.leetcode.p0896.v1;

import java.util.*;

public class MonotonicArray {

    public boolean isMonotonic(int[] nums) {
        int direction = Integer.compare(nums[nums.length - 1], nums[0]);
        for (int i = 1; i < nums.length; i++) {
            int step = Integer.compare(nums[i], nums[i - 1]);
            if (step != 0 && step != direction) return false;
        }
        return true;
    }
}
