package com.jk.explore.problems.leetcode.p2956.v2;

import java.util.*;

public class CommonElements {

    public int[] findIntersectionValues(int[] nums1, int[] nums2) {
        boolean[] in1 = new boolean[101], in2 = new boolean[101];
        for (int x : nums1) in1[x] = true;
        for (int x : nums2) in2[x] = true;
        int a = 0, b = 0;
        for (int x : nums1) if (in2[x]) a++;
        for (int x : nums2) if (in1[x]) b++;
        return new int[]{a, b};
    }
}
