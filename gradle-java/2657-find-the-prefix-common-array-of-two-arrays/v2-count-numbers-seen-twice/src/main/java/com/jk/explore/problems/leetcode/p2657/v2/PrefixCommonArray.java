package com.jk.explore.problems.leetcode.p2657.v2;

import java.util.*;

public class PrefixCommonArray {

    public int[] findThePrefixCommonArray(int[] A, int[] B) {
        boolean[] seen = new boolean[A.length + 1];
        int[] out = new int[A.length];
        int common = 0;
        for (int i = 0; i < A.length; i++) {
            for (int x : new int[]{A[i], B[i]}) {
                if (seen[x]) common++;
                seen[x] = true;
            }
            out[i] = common;
        }
        return out;
    }
}
