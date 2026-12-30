package com.jk.explore.problems.leetcode.p0870.v1;

import java.util.TreeMap;

public class AdvantageShuffle {

    public int[] advantageCount(int[] nums1, int[] nums2) {
        TreeMap<Integer, Integer> own = new TreeMap<>();
        for (int x : nums1) own.merge(x, 1, Integer::sum);
        int[] out = new int[nums2.length];
        for (int i = 0; i < out.length; i++) {
            Integer x = own.higherKey(nums2[i]);
            if (x == null) x = own.firstKey();
            own.merge(x, -1, (a, b) -> a + b == 0 ? null : a + b);
            out[i] = x;
        }
        return out;
    }
}
