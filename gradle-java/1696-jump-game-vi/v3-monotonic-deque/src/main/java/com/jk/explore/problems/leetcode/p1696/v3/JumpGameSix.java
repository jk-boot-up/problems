package com.jk.explore.problems.leetcode.p1696.v3;

import java.util.ArrayDeque;
import java.util.Deque;

public class JumpGameSix {

    public int maxResult(int[] nums, int k) {
        int n = nums.length;
        int[] score = new int[n];
        Deque<Integer> best = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (!best.isEmpty() && best.peekFirst() < i - k) best.pollFirst();
            score[i] = nums[i] + (best.isEmpty() ? 0 : score[best.peekFirst()]);
            while (!best.isEmpty() && score[best.peekLast()] <= score[i]) best.pollLast();
            best.addLast(i);
        }
        return score[n - 1];
    }
}
