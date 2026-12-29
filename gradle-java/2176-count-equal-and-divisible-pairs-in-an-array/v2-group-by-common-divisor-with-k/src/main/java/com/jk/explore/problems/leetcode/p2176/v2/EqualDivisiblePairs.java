package com.jk.explore.problems.leetcode.p2176.v2;

import java.util.*;

public class EqualDivisiblePairs {

    public int countPairs(int[] nums, int k) {
        MyHashMap<Integer, int[]> byValue = new MyHashMap<>(); // value -> count by gcd(i, k)
        int pairs = 0;
        for (int j = 0; j < nums.length; j++) {
            int[] count = byValue.computeIfAbsent(nums[j], v -> new int[k + 1]);
            int g = gcd(j, k);
            for (int d = 1; d <= k; d++) if (d * g % k == 0) pairs += count[d];
            count[g]++;
        }
        return pairs;
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}
