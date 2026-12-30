package com.jk.explore.problems.leetcode.p2099.v2;

import java.util.Comparator;
import java.util.PriorityQueue;

public class LargestSumSubsequence {

    public int[] maxSubsequence(int[] nums, int k) {
        PriorityQueue<Integer> heap = new PriorityQueue<>(Comparator.comparingInt(i -> nums[i]));
        for (int i = 0; i < nums.length; i++) {
            heap.add(i);
            if (heap.size() > k) heap.poll();
        }
        int[] out = new int[k];
        int at = 0;
        for (int i : heap.stream().sorted().toList()) out[at++] = nums[i];
        return out;
    }
}
