package com.jk.explore.problems.leetcode.p1283.v1;

import java.util.*;

public class SmallestDivisor {

    public int smallestDivisor(int[] nums, int threshold) {
        int divisor = 1;
        while (sum(nums, divisor) > threshold) divisor++;
        return divisor;
    }

    private long sum(int[] nums, int divisor) {
        long sum = 0;
        for (int x : nums) sum += (x + divisor - 1) / divisor;
        return sum;
    }
}
