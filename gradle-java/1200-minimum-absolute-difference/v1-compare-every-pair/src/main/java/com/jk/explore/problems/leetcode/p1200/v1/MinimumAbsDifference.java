package com.jk.explore.problems.leetcode.p1200.v1;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class MinimumAbsDifference {

    public List<List<Integer>> minimumAbsDifference(int[] arr) {
        List<List<Integer>> pairs = new ArrayList<>();
        int best = Integer.MAX_VALUE;
        for (int i = 0; i < arr.length; i++) {
            for (int j = i + 1; j < arr.length; j++) {
                int lo = Math.min(arr[i], arr[j]), hi = Math.max(arr[i], arr[j]);
                if (hi - lo < best) {
                    best = hi - lo;
                    pairs.clear();
                }
                if (hi - lo == best) pairs.add(List.of(lo, hi));
            }
        }
        pairs.sort(Comparator.comparingInt(List::getFirst));
        return pairs;
    }
}
