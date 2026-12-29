package com.jk.explore.problems.leetcode.p0668.v2;

import java.util.*;

public class MultiplicationTable {

    public int findKthNumber(int m, int n, int k) {
        int lo = 1, hi = m * n;
        while (lo < hi) {
            int v = (lo + hi) / 2, count = 0;
            for (int i = 1; i <= m; i++) count += Math.min(v / i, n);
            if (count >= k) hi = v;
            else lo = v + 1;
        }
        return lo;
    }
}
