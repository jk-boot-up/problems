package com.jk.explore.problems.leetcode.p0805.v1;

import java.util.Arrays;

public class SplitSameAverage {

    public boolean splitArraySameAverage(int[] nums) {
        int n = nums.length, total = 0, half = n / 2;
        if (n == 1) return false;
        for (int x : nums) total += x;
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = n * nums[i] - total;
        int[] left = sums(Arrays.copyOf(a, half)), right = sums(Arrays.copyOfRange(a, half, n));
        MyHashSet<Integer> some = new MyHashSet<>(); // sums of the left half without the full one
        for (int m = 1; m < left.length - 1; m++) some.add(left[m]);
        int all = left[left.length - 1];
        if (some.contains(0) || all == 0) return true;
        for (int m = 1; m < right.length; m++)
            if (right[m] == 0 || some.contains(-right[m]) || right[m] == -all && m < right.length - 1) return true;
        return false;
    }

    private int[] sums(int[] a) {
        int[] sum = new int[1 << a.length];
        for (int m = 1; m < sum.length; m++) sum[m] = sum[m & m - 1] + a[Integer.numberOfTrailingZeros(m)];
        return sum;
    }
}
