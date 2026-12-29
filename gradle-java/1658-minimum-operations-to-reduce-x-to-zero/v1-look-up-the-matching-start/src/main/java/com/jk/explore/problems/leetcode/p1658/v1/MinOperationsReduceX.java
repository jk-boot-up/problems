package com.jk.explore.problems.leetcode.p1658.v1;

import java.util.*;

public class MinOperationsReduceX {

    public int minOperations(int[] nums, int x) {
        int n = nums.length, sum = 0, best = n + 1;
        MyHashMap<Integer, Integer> left = new MyHashMap<>();
        left.put(0, 0);
        for (int i = 0; i < n; i++) left.put(sum += nums[i], i + 1);
        sum = 0;
        for (int taken = 0; taken <= n; taken++) {
            Integer front = left.get(x - sum);
            if (front != null && front + taken <= n) best = Math.min(best, front + taken);
            if (taken < n) sum += nums[n - 1 - taken];
        }
        return best > n ? -1 : best;
    }
}
