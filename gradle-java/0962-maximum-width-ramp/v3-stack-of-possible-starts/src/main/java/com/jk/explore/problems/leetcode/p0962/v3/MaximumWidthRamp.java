package com.jk.explore.problems.leetcode.p0962.v3;

import java.util.ArrayDeque;
import java.util.Deque;

public class MaximumWidthRamp {

    public int maxWidthRamp(int[] nums) {
        Deque<Integer> starts = new ArrayDeque<>();
        for (int i = 0; i < nums.length; i++)
            if (starts.isEmpty() || nums[i] < nums[starts.peek()]) starts.push(i);
        int best = 0;
        for (int j = nums.length - 1; j > best; j--)
            while (!starts.isEmpty() && nums[starts.peek()] <= nums[j]) best = Math.max(best, j - starts.pop());
        return best;
    }
}
