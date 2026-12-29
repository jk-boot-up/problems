package com.jk.explore.problems.leetcode.p2657.v1;

import java.util.*;

public class PrefixCommonArray {

    public int[] findThePrefixCommonArray(int[] A, int[] B) {
        int[] out = new int[A.length];
        long a = 0, b = 0;
        for (int i = 0; i < A.length; i++) {
            a |= 1L << A[i];
            b |= 1L << B[i];
            out[i] = Long.bitCount(a & b);
        }
        return out;
    }
}
