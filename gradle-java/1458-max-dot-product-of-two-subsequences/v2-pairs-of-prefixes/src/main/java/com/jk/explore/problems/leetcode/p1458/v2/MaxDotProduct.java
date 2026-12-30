package com.jk.explore.problems.leetcode.p1458.v2;

import java.util.Arrays;

public class MaxDotProduct {

    public int maxDotProduct(int[] nums1, int[] nums2) {
        int m = nums2.length;
        int[] best = new int[m + 1];
        Arrays.fill(best, Integer.MIN_VALUE);
        for (int a : nums1) {
            int diagonal = Integer.MIN_VALUE;
            for (int j = 1; j <= m; j++) {
                int above = best[j];
                int paired = a * nums2[j - 1] + Math.max(0, diagonal);
                best[j] = Math.max(paired, Math.max(above, best[j - 1]));
                diagonal = above;
            }
        }
        return best[m];
    }
}
