package com.jk.explore.problems.leetcode.p0526.v1;

import java.util.*;

public class BeautifulArrangement {

    public int countArrangement(int n) {
        int[] numbers = new int[n + 1];
        for (int i = 1; i <= n; i++) numbers[i] = i;
        return fill(numbers, n);
    }

    private int fill(int[] a, int position) {
        if (position < 2) return 1;
        int ways = 0;
        for (int i = 1; i <= position; i++) {
            if (a[i] % position != 0 && position % a[i] != 0) continue;
            swap(a, i, position);
            ways += fill(a, position - 1);
            swap(a, i, position);
        }
        return ways;
    }

    private void swap(int[] a, int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
