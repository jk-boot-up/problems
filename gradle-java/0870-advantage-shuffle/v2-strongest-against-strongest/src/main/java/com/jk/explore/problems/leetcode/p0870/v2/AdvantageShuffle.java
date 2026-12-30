package com.jk.explore.problems.leetcode.p0870.v2;

import java.util.Arrays;
import java.util.Comparator;

public class AdvantageShuffle {

    public int[] advantageCount(int[] nums1, int[] nums2) {
        int n = nums1.length, small = 0, large = n - 1;
        int[] own = nums1.clone(), out = new int[n];
        Arrays.sort(own);
        Integer[] order = new Integer[n];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, Comparator.comparingInt(i -> nums2[i]));
        for (int k = n - 1; k >= 0; k--) {
            int i = order[k];
            out[i] = own[large] > nums2[i] ? own[large--] : own[small++];
        }
        return out;
    }
}
