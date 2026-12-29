package com.jk.explore.problems.leetcode.p2081.v1;

import java.util.*;

public class MirrorNumbers {

    public long kMirror(int k, int n) {
        long sum = 0;
        for (long number = 1; n > 0; number++) {
            if (!isMirror(number, 10) || !isMirror(number, k)) continue;
            sum += number;
            n--;
        }
        return sum;
    }

    private boolean isMirror(long number, int base) {
        long reversed = 0;
        for (long rest = number; rest > 0; rest /= base) reversed = base * reversed + rest % base;
        return reversed == number;
    }
}
