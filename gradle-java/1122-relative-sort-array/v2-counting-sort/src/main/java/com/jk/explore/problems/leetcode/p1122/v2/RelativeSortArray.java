package com.jk.explore.problems.leetcode.p1122.v2;

import java.util.*;

public class RelativeSortArray {

    public int[] relativeSortArray(int[] arr1, int[] arr2) {
        int[] count = new int[1001], out = new int[arr1.length];
        for (int x : arr1) count[x]++;
        int at = 0;
        for (int x : arr2) for (; count[x] > 0; count[x]--) out[at++] = x;
        for (int x = 0; x <= 1000; x++) for (; count[x] > 0; count[x]--) out[at++] = x;
        return out;
    }
}
