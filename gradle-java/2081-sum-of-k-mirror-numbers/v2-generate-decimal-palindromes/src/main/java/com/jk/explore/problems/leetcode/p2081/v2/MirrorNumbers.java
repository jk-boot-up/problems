package com.jk.explore.problems.leetcode.p2081.v2;

import java.util.*;

public class MirrorNumbers {

    public long kMirror(int k, int n) {
        long sum = 0;
        for (long from = 1; ; from *= 10) {
            for (int odd = 1; odd >= 0; odd--) {
                for (long half = from; half < 10 * from; half++) {
                    long number = half;
                    for (long rest = odd == 1 ? half / 10 : half; rest > 0; rest /= 10) number = 10 * number + rest % 10;
                    if (!isMirror(number, k)) continue;
                    sum += number;
                    if (--n == 0) return sum;
                }
            }
        }
    }

    private boolean isMirror(long number, int base) {
        long reversed = 0;
        for (long rest = number; rest > 0; rest /= base) reversed = base * reversed + rest % base;
        return reversed == number;
    }
}
