package com.jk.explore.problems.leetcode.p1526.v1;

import java.util.*;

public class MinIncrementsOnSubarrays {

    public int minNumberOperations(int[] target) {
        return solve(target, 0, target.length, 0);
    }

    private int solve(int[] a, int from, int to, int base) {
        if (from >= to) return 0;
        int low = from;
        for (int i = from; i < to; i++) if (a[i] < a[low]) low = i;
        return a[low] - base + solve(a, from, low, a[low]) + solve(a, low + 1, to, a[low]);
    }
}
