package com.jk.explore.problems.leetcode.p1480.v1;

import java.util.*;

public class RunningSum {

    public int[] runningSum(int[] nums) {
        int[] sums = new int[nums.length];
        for (int i = 0; i < nums.length; i++) for (int j = 0; j <= i; j++) sums[i] += nums[j];
        return sums;
    }
}
