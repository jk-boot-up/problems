package com.jk.explore.problems.leetcode.p1652.v2;

import java.util.*;

public class DefuseTheBomb {

    public int[] decrypt(int[] code, int k) {
        int n = code.length, sum = 0;
        int[] out = new int[n];
        int from = k > 0 ? 1 : n + k, size = Math.abs(k);
        for (int i = 0; i < size; i++) sum += code[(from + i) % n];
        for (int i = 0; i < n; i++) {
            out[i] = sum;
            sum += code[(from + size + i) % n] - code[(from + i) % n];
        }
        return out;
    }
}
