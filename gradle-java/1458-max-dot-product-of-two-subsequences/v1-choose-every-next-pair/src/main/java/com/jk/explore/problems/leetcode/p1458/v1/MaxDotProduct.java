package com.jk.explore.problems.leetcode.p1458.v1;

import java.util.*;

public class MaxDotProduct {

    public int maxDotProduct(int[] nums1, int[] nums2) {
        int best = Integer.MIN_VALUE;
        for (int i = 0; i < nums1.length; i++)
            for (int j = 0; j < nums2.length; j++)
                best = Math.max(best, nums1[i] * nums2[j] + Math.max(0, rest(nums1, nums2, i + 1, j + 1)));
        return best;
    }

    private int rest(int[] a, int[] b, int from1, int from2) {
        int best = 0; // stop here
        for (int i = from1; i < a.length; i++)
            for (int j = from2; j < b.length; j++) best = Math.max(best, a[i] * b[j] + rest(a, b, i + 1, j + 1));
        return best;
    }
}
