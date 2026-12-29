package com.jk.explore.problems.leetcode.p0633.v2;

import java.util.*;

public class SumOfSquareNumbers {

    public boolean judgeSquareSum(int c) {
        long a = 0, b = (long) Math.sqrt(c);
        while (a <= b) {
            long sum = a * a + b * b;
            if (sum == c) return true;
            if (sum < c) a++;
            else b--;
        }
        return false;
    }
}
