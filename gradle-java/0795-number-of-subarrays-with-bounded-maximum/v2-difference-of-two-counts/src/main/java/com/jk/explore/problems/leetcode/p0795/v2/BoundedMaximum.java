package com.jk.explore.problems.leetcode.p0795.v2;

import java.util.*;

public class BoundedMaximum {

    public int numSubarrayBoundedMax(int[] nums, int left, int right) {
        return atMost(nums, right) - atMost(nums, left - 1);
    }

    private int atMost(int[] nums, int limit) {
        int total = 0, run = 0;
        for (int x : nums) {
            run = x <= limit ? run + 1 : 0;
            total += run;
        }
        return total;
    }
}
