package com.jk.explore.problems.leetcode.p2333.v1;

import java.util.Arrays;

public class MinSumSquaredDifference {

    public long minSumSquareDiff(int[] nums1, int[] nums2, int k1, int k2) {
        int n = nums1.length;
        int[] d = new int[n];
        for (int i = 0; i < n; i++) d[i] = Math.abs(nums1[i] - nums2[i]);
        Arrays.sort(d);
        long steps = (long) k1 + k2, sum = 0;
        int i = n - 1;
        long height = d[i];
        while (height > 0) {
            while (i > 0 && d[i - 1] >= height) i--;
            long width = n - i, next = i > 0 ? d[i - 1] : 0, cost = width * (height - next);
            if (cost > steps) {
                height -= steps / width;
                long lower = steps % width;
                sum = lower * (height - 1) * (height - 1) + (width - lower) * height * height;
                break;
            }
            steps -= cost;
            height = next;
        }
        for (int j = 0; j < i && height > 0; j++) sum += (long) d[j] * d[j];
        return sum;
    }
}
