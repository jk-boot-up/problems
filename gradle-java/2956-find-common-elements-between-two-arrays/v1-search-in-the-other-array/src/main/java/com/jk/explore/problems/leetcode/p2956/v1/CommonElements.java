package com.jk.explore.problems.leetcode.p2956.v1;

import java.util.*;

public class CommonElements {

    public int[] findIntersectionValues(int[] nums1, int[] nums2) {
        return new int[]{found(nums1, nums2), found(nums2, nums1)};
    }

    private int found(int[] a, int[] b) {
        int count = 0;
        for (int x : a) {
            int i = 0;
            while (i < b.length && b[i] != x) i++;
            if (i < b.length) count++;
        }
        return count;
    }
}
