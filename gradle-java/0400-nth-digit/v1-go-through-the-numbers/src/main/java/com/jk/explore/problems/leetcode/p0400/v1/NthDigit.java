package com.jk.explore.problems.leetcode.p0400.v1;

import java.util.*;

public class NthDigit {

    public int findNthDigit(int n) {
        int number = 1, digits = 1;
        for (long limit = 10; n > digits; number++) {
            n -= digits;
            if (number + 1 == limit) {
                limit *= 10;
                digits++;
            }
        }
        return String.valueOf(number).charAt(n - 1) - '0';
    }
}
