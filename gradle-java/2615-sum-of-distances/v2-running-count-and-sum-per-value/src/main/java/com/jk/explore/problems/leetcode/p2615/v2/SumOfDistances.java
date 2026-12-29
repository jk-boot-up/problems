package com.jk.explore.problems.leetcode.p2615.v2;

import java.util.*;

public class SumOfDistances {

    public long[] distance(int[] nums) {
        int n = nums.length;
        long[] out = new long[n];
        for (int side = 0; side < 2; side++) {
            MyHashMap<Integer, long[]> seen = new MyHashMap<>(); // count and index sum
            for (int k = 0; k < n; k++) {
                int i = side == 0 ? k : n - 1 - k;
                long[] s = seen.computeIfAbsent(nums[i], x -> new long[2]);
                out[i] += Math.abs(s[0] * i - s[1]);
                s[0]++;
                s[1] += i;
            }
        }
        return out;
    }
}
