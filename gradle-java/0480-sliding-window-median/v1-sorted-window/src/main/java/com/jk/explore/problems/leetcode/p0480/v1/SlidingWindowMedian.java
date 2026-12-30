package com.jk.explore.problems.leetcode.p0480.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class SlidingWindowMedian {

    public double[] medianSlidingWindow(int[] nums, int k) {
        List<Integer> window = new ArrayList<>();
        double[] medians = new double[nums.length - k + 1];
        for (int i = 0; i < nums.length; i++) {
            if (i >= k) window.remove(Collections.binarySearch(window, nums[i - k]));
            int at = Collections.binarySearch(window, nums[i]);
            window.add(at < 0 ? -at - 1 : at, nums[i]);
            if (i >= k - 1) medians[i - k + 1] = ((double) window.get((k - 1) / 2) + window.get(k / 2)) / 2;
        }
        return medians;
    }
}
