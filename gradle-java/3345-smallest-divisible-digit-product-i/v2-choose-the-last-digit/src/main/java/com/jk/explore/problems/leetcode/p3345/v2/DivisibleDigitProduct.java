package com.jk.explore.problems.leetcode.p3345.v2;

import java.util.*;

public class DivisibleDigitProduct {

    public int smallestNumber(int n, int t) {
        int front = 1;
        for (int rest = n / 10; rest > 0; rest /= 10) front *= rest % 10;
        int tens = n - n % 10;
        for (int last = n % 10; last < 10; last++) if (front * last % t == 0) return tens + last;
        return tens + 10;
    }
}
