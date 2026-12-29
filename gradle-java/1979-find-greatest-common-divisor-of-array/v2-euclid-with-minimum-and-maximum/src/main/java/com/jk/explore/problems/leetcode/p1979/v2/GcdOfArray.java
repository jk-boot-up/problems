package com.jk.explore.problems.leetcode.p1979.v2;

import java.util.*;

public class GcdOfArray {

    public int findGCD(int[] nums) {
        int min = nums[0], max = nums[0];
        for (int x : nums) {
            min = Math.min(min, x);
            max = Math.max(max, x);
        }
        while (min > 0) {
            int rest = max % min;
            max = min;
            min = rest;
        }
        return max;
    }
}
