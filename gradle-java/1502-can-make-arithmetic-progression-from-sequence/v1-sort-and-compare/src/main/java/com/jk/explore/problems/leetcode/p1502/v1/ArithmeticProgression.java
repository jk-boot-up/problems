package com.jk.explore.problems.leetcode.p1502.v1;

import java.util.Arrays;

public class ArithmeticProgression {

    public boolean canMakeArithmeticProgression(int[] arr) {
        int[] a = arr.clone();
        Arrays.sort(a);
        for (int i = 2; i < a.length; i++) if (a[i] - a[i - 1] != a[1] - a[0]) return false;
        return true;
    }
}
