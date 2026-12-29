package com.jk.explore.problems.leetcode.p0869.v2;

import java.util.*;

public class ReorderedPowerOfTwo {

    public boolean reorderedPowerOf2(int n) {
        long wanted = signature(n);
        for (int power = 1; power > 0; power <<= 1) if (signature(power) == wanted) return true;
        return false;
    }

    private long signature(int x) {
        long counts = 0;
        for (; x > 0; x /= 10) counts += (long) Math.pow(10, x % 10);
        return counts;
    }
}
