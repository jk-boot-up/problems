package com.jk.explore.problems.leetcode.p0679.v2;

import java.util.*;

public class TwentyFourGame {

    public boolean judgePoint24(int[] cards) {
        double[] a = new double[4];
        for (int i = 0; i < 4; i++) a[i] = cards[i];
        return solve(a);
    }

    private boolean solve(double[] a) {
        int n = a.length;
        if (n == 1) return Math.abs(a[0] - 24) < 1e-6;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                double[] next = new double[n - 1];
                for (int k = 0, m = 0; k < n; k++) if (k != i && k != j) next[m++] = a[k];
                double x = a[i], y = a[j];
                for (double r : new double[]{x + y, x - y, y - x, x * y, x / y, y / x}) {
                    if (Double.isInfinite(r) || Double.isNaN(r)) continue;
                    next[n - 2] = r;
                    if (solve(next)) return true;
                }
            }
        }
        return false;
    }
}
