package com.jk.explore.problems.leetcode.p0873.v1;

import java.util.*;

public class LongestFibonacciSubsequence {

    public int lenLongestFibSubseq(int[] arr) {
        MyHashSet<Integer> values = new MyHashSet<>();
        for (int x : arr) values.add(x);
        int best = 0;
        for (int i = 0; i < arr.length; i++) {
            for (int j = i + 1; j < arr.length; j++) {
                int a = arr[i], b = arr[j], length = 2;
                while (values.contains(a + b)) {
                    b += a;
                    a = b - a;
                    length++;
                }
                if (length > 2) best = Math.max(best, length);
            }
        }
        return best;
    }
}
