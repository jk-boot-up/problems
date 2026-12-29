package com.jk.explore.problems.leetcode.p0795.v1;

import java.util.*;

public class BoundedMaximum {

    public int numSubarrayBoundedMax(int[] nums, int left, int right) {
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            int max = 0;
            for (int j = i; j < nums.length; j++) {
                max = Math.max(max, nums[j]);
                if (max > right) break;
                if (max >= left) total++;
            }
        }
        return total;
    }
}
