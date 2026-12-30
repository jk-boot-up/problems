package com.jk.explore.problems.leetcode.p2215.v1;

import java.util.ArrayList;
import java.util.List;

public class DifferenceOfTwoArrays {

    public List<List<Integer>> findDifference(int[] nums1, int[] nums2) {
        return List.of(onlyIn(nums1, nums2), onlyIn(nums2, nums1));
    }

    private List<Integer> onlyIn(int[] a, int[] b) {
        List<Integer> out = new ArrayList<>();
        for (int x : a) {
            boolean found = out.contains(x);
            for (int y : b) if (y == x) found = true;
            if (!found) out.add(x);
        }
        return out;
    }
}
