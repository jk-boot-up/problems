package com.jk.explore.problems.leetcode.p0373.v1;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class KSmallestPairs {

    public List<List<Integer>> kSmallestPairs(int[] nums1, int[] nums2, int k) {
        List<List<Integer>> pairs = new ArrayList<>();
        for (int i = 0; i < Math.min(k, nums1.length); i++)
            for (int j = 0; j < Math.min(k, nums2.length); j++) pairs.add(List.of(nums1[i], nums2[j]));
        pairs.sort(Comparator.comparingInt(p -> p.get(0) + p.get(1)));
        return new ArrayList<>(pairs.subList(0, Math.min(k, pairs.size())));
    }
}
