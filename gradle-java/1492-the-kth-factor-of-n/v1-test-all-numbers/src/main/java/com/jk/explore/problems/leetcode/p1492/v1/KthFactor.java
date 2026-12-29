package com.jk.explore.problems.leetcode.p1492.v1;

import java.util.*;

public class KthFactor {

    public int kthFactor(int n, int k) {
        for (int d = 1; d <= n; d++) if (n % d == 0 && --k == 0) return d;
        return -1;
    }
}
