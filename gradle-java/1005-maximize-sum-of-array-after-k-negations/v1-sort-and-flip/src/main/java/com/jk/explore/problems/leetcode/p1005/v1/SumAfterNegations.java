package com.jk.explore.problems.leetcode.p1005.v1;

import java.util.Arrays;

public class SumAfterNegations {

    public int largestSumAfterKNegations(int[] nums, int k) {
        int[] a = nums.clone();
        Arrays.sort(a);
        for (int i = 0; i < a.length && k > 0 && a[i] < 0; i++, k--) a[i] = -a[i];
        int sum = 0, smallest = Integer.MAX_VALUE;
        for (int x : a) {
            sum += x;
            smallest = Math.min(smallest, x < 0 ? -x : x);
        }
        return k % 2 == 0 ? sum : sum - 2 * smallest;
    }
}
