package com.jk.explore.problems.leetcode.p1492.v2;

import java.util.*;

public class KthFactor {

    public int kthFactor(int n, int k) {
        int d = 1;
        for (; d * d < n; d++) if (n % d == 0 && --k == 0) return d;
        if (d * d > n) d--; // only an exact root is its own partner
        for (; d > 0; d--) if (n % d == 0 && --k == 0) return n / d;
        return -1;
    }
}
