package com.jk.explore.problems.leetcode.p0907.v2;

import java.util.*;

public class SumSubarrayMins {

    public int sumSubarrayMins(int[] arr) {
        int n = arr.length, top = -1;
        int[] stack = new int[n];
        long sum = 0;
        for (int r = 0; r <= n; r++) {
            while (top >= 0 && (r == n || arr[stack[top]] >= arr[r])) {
                int i = stack[top--], l = top >= 0 ? stack[top] : -1;
                sum += (long) arr[i] * (i - l) * (r - i);
            }
            if (r < n) stack[++top] = r;
        }
        return (int) (sum % 1_000_000_007);
    }
}
