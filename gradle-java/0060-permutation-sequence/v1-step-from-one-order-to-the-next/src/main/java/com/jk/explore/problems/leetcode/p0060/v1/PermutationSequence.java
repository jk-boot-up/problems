package com.jk.explore.problems.leetcode.p0060.v1;

import java.util.*;

public class PermutationSequence {

    public String getPermutation(int n, int k) {
        char[] digits = "123456789".substring(0, n).toCharArray();
        for (int step = 1; step < k; step++) next(digits);
        return new String(digits);
    }

    private void next(char[] a) {
        int i = a.length - 2;
        while (a[i] > a[i + 1]) i--;
        int j = a.length - 1;
        while (a[j] < a[i]) j--;
        swap(a, i, j);
        for (int l = i + 1, r = a.length - 1; l < r; l++, r--) swap(a, l, r);
    }

    private void swap(char[] a, int i, int j) {
        char t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
