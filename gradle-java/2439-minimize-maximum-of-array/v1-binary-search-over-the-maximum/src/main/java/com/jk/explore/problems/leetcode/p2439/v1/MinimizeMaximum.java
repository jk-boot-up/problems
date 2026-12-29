package com.jk.explore.problems.leetcode.p2439.v1;

import java.util.*;

public class MinimizeMaximum {

    public int minimizeArrayValue(int[] nums) {
        int lo = 0, hi = 0;
        for (int x : nums) hi = Math.max(hi, x);
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (possible(nums, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean possible(int[] nums, int limit) {
        long excess = 0;
        for (int i = nums.length - 1; i > 0; i--) excess = Math.max(0, excess + nums[i] - limit);
        return excess + nums[0] <= limit;
    }
}
