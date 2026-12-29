package com.jk.explore.problems.leetcode.p2333.v2;

import java.util.*;

public class MinSumSquaredDifference {

    public long minSumSquareDiff(int[] nums1, int[] nums2, int k1, int k2) {
        long steps = (long) k1 + k2, sum = 0;
        long[] count = new long[100_001];
        for (int i = 0; i < nums1.length; i++) count[Math.abs(nums1[i] - nums2[i])]++;
        for (int d = 100_000; d > 0; d--) {
            long lowered = Math.min(steps, count[d]);
            steps -= lowered;
            count[d - 1] += lowered;
            sum += (count[d] - lowered) * d * d;
        }
        return sum;
    }
}
