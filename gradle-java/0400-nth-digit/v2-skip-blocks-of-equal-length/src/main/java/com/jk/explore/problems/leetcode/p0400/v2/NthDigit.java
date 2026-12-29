package com.jk.explore.problems.leetcode.p0400.v2;

import java.util.*;

public class NthDigit {

    public int findNthDigit(int n) {
        long rest = n, first = 1;
        int digits = 1;
        while (rest > 9 * first * digits) {
            rest -= 9 * first * digits;
            first *= 10;
            digits++;
        }
        long number = first + (rest - 1) / digits;
        return String.valueOf(number).charAt((int) ((rest - 1) % digits)) - '0';
    }
}
