package com.jk.explore.problems.leetcode.p2040.v1;

import java.util.Arrays;

public class KthProduct {

    public long kthSmallestProduct(int[] nums1, int[] nums2, long k) {
        long[] products = new long[nums1.length * nums2.length];
        int i = 0;
        for (long a : nums1) for (int b : nums2) products[i++] = a * b;
        Arrays.sort(products);
        return products[(int) k - 1];
    }
}
