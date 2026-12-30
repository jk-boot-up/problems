package com.jk.explore.problems.leetcode.p0480.v2;

import java.util.Comparator;
import java.util.TreeSet;

public class SlidingWindowMedian {

    public double[] medianSlidingWindow(int[] nums, int k) {
        Comparator<Integer> byValue = (a, b) -> nums[a] != nums[b] ? Integer.compare(nums[a], nums[b]) : Integer.compare(a, b);
        TreeSet<Integer> low = new TreeSet<>(byValue), high = new TreeSet<>(byValue);
        double[] medians = new double[nums.length - k + 1];
        for (int i = 0; i < nums.length; i++) {
            if (i >= k && !low.remove(i - k)) high.remove(i - k);
            low.add(i);
            high.add(low.pollLast());
            while (low.size() < high.size()) low.add(high.pollFirst());
            if (i < k - 1) continue;
            long middle = nums[low.last()];
            medians[i - k + 1] = k % 2 == 1 ? middle : (middle + nums[high.first()]) / 2.0;
        }
        return medians;
    }
}
