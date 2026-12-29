package com.jk.explore.problems.leetcode.p1481.v2;

import java.util.*;

public class LeastUniqueIntegers {

    public int findLeastNumOfUniqueInts(int[] arr, int k) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        for (int x : arr) count.merge(x, 1, Integer::sum);
        int[] values = new int[arr.length + 1]; // values[f]: how many values occur f times
        for (int f : count.values()) values[f]++;
        int left = count.size();
        for (int f = 1; f <= k; f++) {
            int gone = Math.min(k / f, values[f]);
            left -= gone;
            k -= gone * f;
        }
        return left;
    }
}
