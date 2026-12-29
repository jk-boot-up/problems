package com.jk.explore.problems.leetcode.p3336.v1;

import java.util.*;

public class EqualGcdSubsequences {

    public int subsequencePairCount(int[] nums) {
        return (int) (count(nums, 0, 0, 0) % 1_000_000_007);
    }

    private long count(int[] nums, int i, int a, int b) {
        if (i == nums.length) return a == b && a > 0 ? 1 : 0;
        return count(nums, i + 1, a, b) + count(nums, i + 1, gcd(a, nums[i]), b) + count(nums, i + 1, a, gcd(b, nums[i]));
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}
