package com.jk.explore.problems.leetcode.p1356.v2;

import java.util.Arrays;

public class SortByBits {

    public int[] sortByBits(int[] arr) {
        int[] keys = new int[arr.length];
        for (int i = 0; i < arr.length; i++) keys[i] = Integer.bitCount(arr[i]) * 100000 + arr[i];
        Arrays.sort(keys);
        for (int i = 0; i < keys.length; i++) keys[i] %= 100000;
        return keys;
    }
}
