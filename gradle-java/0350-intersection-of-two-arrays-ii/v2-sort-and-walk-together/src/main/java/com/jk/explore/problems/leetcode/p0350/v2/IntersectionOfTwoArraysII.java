package com.jk.explore.problems.leetcode.p0350.v2;

import java.util.Arrays;

public class IntersectionOfTwoArraysII {

    public int[] intersect(int[] nums1, int[] nums2) {
        int[] a = nums1.clone(), b = nums2.clone(), out = new int[Math.min(a.length, b.length)];
        Arrays.sort(a);
        Arrays.sort(b);
        int size = 0;
        for (int i = 0, j = 0; i < a.length && j < b.length; ) {
            if (a[i] == b[j]) out[size++] = a[i];
            int difference = Integer.compare(a[i], b[j]);
            if (difference <= 0) i++;
            if (difference >= 0) j++;
        }
        return Arrays.copyOf(out, size);
    }
}
