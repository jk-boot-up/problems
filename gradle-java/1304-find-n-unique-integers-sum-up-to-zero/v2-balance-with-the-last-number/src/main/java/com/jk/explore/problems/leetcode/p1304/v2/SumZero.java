package com.jk.explore.problems.leetcode.p1304.v2;

import java.util.*;

public class SumZero {

    public int[] sumZero(int n) {
        int[] out = new int[n];
        for (int i = 1; i < n; i++) {
            out[i - 1] = i;
            out[n - 1] -= i;
        }
        return out;
    }
}
