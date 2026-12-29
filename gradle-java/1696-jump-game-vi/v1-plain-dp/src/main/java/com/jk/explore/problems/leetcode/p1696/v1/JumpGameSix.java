package com.jk.explore.problems.leetcode.p1696.v1;

import java.util.*;

public class JumpGameSix {

    public int maxResult(int[] nums, int k) {
        int n = nums.length;
        int[] score = new int[n];
        score[0] = nums[0];
        for (int i = 1; i < n; i++) {
            int best = Integer.MIN_VALUE;
            for (int j = Math.max(0, i - k); j < i; j++) best = Math.max(best, score[j]);
            score[i] = nums[i] + best;
        }
        return score[n - 1];
    }
}
