package com.jk.explore.problems.leetcode.p1652.v1;

import java.util.*;

public class DefuseTheBomb {

    public int[] decrypt(int[] code, int k) {
        int n = code.length, step = Integer.signum(k);
        int[] out = new int[n];
        for (int i = 0; i < n; i++)
            for (int j = step; j != k + step && k != 0; j += step) out[i] += code[(i + j + n) % n];
        return out;
    }
}
