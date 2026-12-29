package com.jk.explore.problems.leetcode.p0670.v1;

import java.util.*;

public class MaximumSwap {

    public int maximumSwap(int num) {
        char[] d = String.valueOf(num).toCharArray();
        int best = num;
        for (int i = 0; i < d.length; i++) {
            for (int j = i + 1; j < d.length; j++) {
                swap(d, i, j);
                best = Math.max(best, Integer.parseInt(new String(d)));
                swap(d, i, j);
            }
        }
        return best;
    }

    private void swap(char[] d, int i, int j) {
        char t = d[i];
        d[i] = d[j];
        d[j] = t;
    }
}
