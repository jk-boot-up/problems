package com.jk.explore.problems.leetcode.p0029.v2;

import java.util.*;

public class DivideTwoIntegers {

    public int divide(int dividend, int divisor) {
        long rest = Math.abs((long) dividend), d = Math.abs((long) divisor), quotient = 0;
        for (int i = 31; i >= 0; i--) {
            if (d << i > rest) continue;
            rest -= d << i;
            quotient |= 1L << i;
        }
        if (dividend < 0 != divisor < 0) quotient = -quotient;
        return (int) Math.min(quotient, Integer.MAX_VALUE);
    }
}
