package com.jk.explore.problems.leetcode.p0349.v2;

import java.util.Arrays;

public class IntersectionOfTwoArrays {

    public int[] intersection(int[] nums1, int[] nums2) {
        int[] a = nums1.clone(), b = nums2.clone();
        Arrays.sort(a);
        Arrays.sort(b);
        int[] out = new int[Math.min(a.length, b.length)];
        int size = 0;
        for (int i = 0, j = 0; i < a.length && j < b.length; ) {
            if (a[i] < b[j]) {
                i++;
            } else if (a[i] > b[j]) {
                j++;
            } else {
                if (size == 0 || out[size - 1] != a[i]) out[size++] = a[i];
                i++;
                j++;
            }
        }
        return Arrays.copyOf(out, size);
    }
}
