package com.jk.explore.problems.leetcode.p2918.v2;

import java.util.*;

public class MinimumEqualSum {

    public long minSum(int[] nums1, int[] nums2) {
        long a = smallest(nums1), b = smallest(nums2);
        if (a < b && !hasZero(nums1) || b < a && !hasZero(nums2)) return -1;
        return Math.max(a, b);
    }

    private long smallest(int[] nums) {
        long sum = 0;
        for (int x : nums) sum += Math.max(x, 1);
        return sum;
    }

    private boolean hasZero(int[] nums) {
        for (int x : nums) if (x == 0) return true;
        return false;
    }
}
