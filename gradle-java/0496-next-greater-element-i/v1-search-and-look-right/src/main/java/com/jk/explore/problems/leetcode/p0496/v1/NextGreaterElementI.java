package com.jk.explore.problems.leetcode.p0496.v1;

import java.util.*;

public class NextGreaterElementI {

    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        int[] out = new int[nums1.length];
        for (int i = 0; i < nums1.length; i++) {
            int j = 0;
            while (nums2[j] != nums1[i]) j++;
            while (j < nums2.length && nums2[j] <= nums1[i]) j++;
            out[i] = j < nums2.length ? nums2[j] : -1;
        }
        return out;
    }
}
