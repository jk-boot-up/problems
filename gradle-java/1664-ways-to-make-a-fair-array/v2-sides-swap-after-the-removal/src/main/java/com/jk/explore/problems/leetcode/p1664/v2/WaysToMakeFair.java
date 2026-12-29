package com.jk.explore.problems.leetcode.p1664.v2;

import java.util.*;

public class WaysToMakeFair {

    public int waysToMakeFair(int[] nums) {
        int[] left = new int[2], right = new int[2];
        for (int i = 0; i < nums.length; i++) right[i % 2] += nums[i];
        int ways = 0;
        for (int i = 0; i < nums.length; i++) {
            right[i % 2] -= nums[i];
            if (left[0] + right[1] == left[1] + right[0]) ways++;
            left[i % 2] += nums[i];
        }
        return ways;
    }
}
