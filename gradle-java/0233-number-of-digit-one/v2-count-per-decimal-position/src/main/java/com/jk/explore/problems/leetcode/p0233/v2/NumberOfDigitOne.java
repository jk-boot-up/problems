package com.jk.explore.problems.leetcode.p0233.v2;

import java.util.*;

public class NumberOfDigitOne {

    public int countDigitOne(int n) {
        long count = 0;
        for (long p = 1; p <= n; p *= 10) {
            long high = n / (10 * p), digit = n / p % 10, low = n % p;
            count += high * p;
            if (digit > 1) count += p;
            else if (digit == 1) count += low + 1;
        }
        return (int) count;
    }
}
