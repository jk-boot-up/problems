package com.jk.explore.problems.leetcode.p0633.v1;

import java.util.*;

public class SumOfSquareNumbers {

    public boolean judgeSquareSum(int c) {
        for (int p = 2; (long) p * p <= c; p++) {
            int exponent = 0;
            for (; c % p == 0; c /= p) exponent++;
            if (p % 4 == 3 && exponent % 2 == 1) return false;
        }
        return c % 4 != 3;
    }
}
