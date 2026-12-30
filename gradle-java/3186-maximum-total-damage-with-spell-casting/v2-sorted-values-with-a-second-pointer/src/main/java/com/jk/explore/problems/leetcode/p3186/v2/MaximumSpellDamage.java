package com.jk.explore.problems.leetcode.p3186.v2;

import java.util.Arrays;

public class MaximumSpellDamage {

    public long maximumTotalDamage(int[] power) {
        int[] a = power.clone();
        Arrays.sort(a);
        int n = a.length;
        long[] best = new long[n + 1];
        for (int i = 0, allowed = 0; i < n; ) {
            int j = i;
            while (j < n && a[j] == a[i]) j++;
            while (a[allowed] < a[i] - 2) allowed++;
            long total = Math.max(best[i], best[allowed] + (long) (j - i) * a[i]);
            while (i < j) best[++i] = i == j ? total : best[i - 1];
        }
        return best[n];
    }
}
