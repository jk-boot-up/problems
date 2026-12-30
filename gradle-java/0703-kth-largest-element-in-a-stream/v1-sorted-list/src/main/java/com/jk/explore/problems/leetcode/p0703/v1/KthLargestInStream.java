package com.jk.explore.problems.leetcode.p0703.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class KthLargestInStream {

    private final int k;
    private final List<Integer> sorted = new ArrayList<>();

    public KthLargestInStream(int k, int[] nums) {
        this.k = k;
        for (int x : nums) sorted.add(x);
        Collections.sort(sorted);
    }

    public int add(int val) {
        int i = Collections.binarySearch(sorted, val);
        sorted.add(i < 0 ? -i - 1 : i, val);
        return sorted.get(sorted.size() - k);
    }
}
