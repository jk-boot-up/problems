package com.jk.explore.problems.leetcode.p0239.v2;

import java.util.PriorityQueue;

public class SlidingWindowMaximum {

    public int[] maxSlidingWindow(int[] nums, int k) {
        int[] out = new int[nums.length - k + 1];
        PriorityQueue<Integer> heap = new PriorityQueue<>((a, b) -> Integer.compare(nums[b], nums[a]));
        for (int i = 0; i < nums.length; i++) {
            heap.add(i);
            while (heap.peek() <= i - k) heap.poll();
            if (i >= k - 1) out[i - k + 1] = nums[heap.peek()];
        }
        return out;
    }
}
