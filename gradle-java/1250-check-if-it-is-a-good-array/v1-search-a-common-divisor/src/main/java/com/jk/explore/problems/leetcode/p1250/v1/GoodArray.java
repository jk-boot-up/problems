package com.jk.explore.problems.leetcode.p1250.v1;

import java.util.*;

public class GoodArray {

    public boolean isGoodArray(int[] nums) {
        int first = nums[0];
        if (first == 1) return true;
        if (dividesAll(nums, first)) return false;
        for (int d = 2; (long) d * d <= first; d++)
            if (first % d == 0 && (dividesAll(nums, d) || dividesAll(nums, first / d))) return false;
        return true;
    }

    private boolean dividesAll(int[] nums, int d) {
        for (int x : nums) if (x % d != 0) return false;
        return true;
    }
}
