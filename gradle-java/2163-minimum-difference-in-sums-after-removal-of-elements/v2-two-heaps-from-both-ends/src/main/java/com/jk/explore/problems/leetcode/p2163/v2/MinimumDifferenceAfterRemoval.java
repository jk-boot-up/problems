package com.jk.explore.problems.leetcode.p2163.v2;

import java.util.Comparator;
import java.util.PriorityQueue;

public class MinimumDifferenceAfterRemoval {

    public long minimumDifference(int[] nums) {
        int n = nums.length / 3;
        long[] left = new long[n + 1]; // smallest n of the first n + i numbers
        PriorityQueue<Integer> heap = new PriorityQueue<>(Comparator.reverseOrder());
        long sum = 0;
        for (int i = 0; i < 2 * n; i++) {
            heap.add(nums[i]);
            sum += nums[i];
            if (i >= n) sum -= heap.poll();
            if (i >= n - 1) left[i - n + 1] = sum;
        }
        heap = new PriorityQueue<>();
        sum = 0;
        long best = Long.MAX_VALUE;
        for (int i = 3 * n - 1; i >= n; i--) {
            heap.add(nums[i]);
            sum += nums[i];
            if (i < 2 * n) sum -= heap.poll();
            if (i <= 2 * n) best = Math.min(best, left[i - n] - sum);
        }
        return best;
    }
}
