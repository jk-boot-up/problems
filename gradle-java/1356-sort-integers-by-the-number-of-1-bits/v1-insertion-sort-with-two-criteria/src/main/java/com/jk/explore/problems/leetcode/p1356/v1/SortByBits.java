package com.jk.explore.problems.leetcode.p1356.v1;

import java.util.*;

public class SortByBits {

    public int[] sortByBits(int[] arr) {
        for (int i = 1; i < arr.length; i++) {
            int x = arr[i], j = i;
            for (; j > 0 && before(x, arr[j - 1]); j--) arr[j] = arr[j - 1];
            arr[j] = x;
        }
        return arr;
    }

    private boolean before(int a, int b) {
        int bitsA = Integer.bitCount(a), bitsB = Integer.bitCount(b);
        return bitsA != bitsB ? bitsA < bitsB : a < b;
    }
}
