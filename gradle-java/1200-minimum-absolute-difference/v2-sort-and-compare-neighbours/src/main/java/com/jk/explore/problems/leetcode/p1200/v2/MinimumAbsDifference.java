package com.jk.explore.problems.leetcode.p1200.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class MinimumAbsDifference {

    public List<List<Integer>> minimumAbsDifference(int[] arr) {
        int[] a = arr.clone();
        Arrays.sort(a);
        List<List<Integer>> pairs = new ArrayList<>();
        int best = Integer.MAX_VALUE;
        for (int i = 1; i < a.length; i++) {
            int gap = a[i] - a[i - 1];
            if (gap < best) {
                best = gap;
                pairs.clear();
            }
            if (gap == best) pairs.add(List.of(a[i - 1], a[i]));
        }
        return pairs;
    }
}
