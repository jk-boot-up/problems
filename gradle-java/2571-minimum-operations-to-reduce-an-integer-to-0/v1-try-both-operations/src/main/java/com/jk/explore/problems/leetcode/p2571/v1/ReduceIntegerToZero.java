package com.jk.explore.problems.leetcode.p2571.v1;

import java.util.*;

public class ReduceIntegerToZero {

    public int minOperations(int n) {
        while (n % 2 == 0) n /= 2;
        if (n == 1) return 1;
        return 1 + Math.min(minOperations(n + 1), minOperations(n - 1));
    }
}
