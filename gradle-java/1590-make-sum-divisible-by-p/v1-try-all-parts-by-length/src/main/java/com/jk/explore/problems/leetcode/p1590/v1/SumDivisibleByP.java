package com.jk.explore.problems.leetcode.p1590.v1;

import java.util.*;

public class SumDivisibleByP {

    public int minSubarray(int[] nums, int p) {
        long total = 0;
        for (int x : nums) total += x;
        if (total % p == 0) return 0;
        for (int length = 1; length < nums.length; length++) {
            long part = 0;
            for (int i = 0; i < nums.length; i++) {
                part += nums[i];
                if (i >= length) part -= nums[i - length];
                if (i >= length - 1 && (total - part) % p == 0) return length;
            }
        }
        return -1;
    }
}
