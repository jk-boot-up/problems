package com.jk.explore.problems.leetcode.p0263.v1;

import java.util.*;

public class UglyNumber {

    public boolean isUgly(int n) {
        if (n <= 0) return false;
        for (int p = 2; (long) p * p <= n; p++) {
            while (n % p == 0) {
                if (p > 5) return false;
                n /= p;
            }
        }
        return n <= 5;
    }
}
