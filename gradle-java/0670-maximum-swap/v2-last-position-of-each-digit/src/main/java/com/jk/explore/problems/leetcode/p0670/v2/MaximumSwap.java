package com.jk.explore.problems.leetcode.p0670.v2;

import java.util.*;

public class MaximumSwap {

    public int maximumSwap(int num) {
        char[] d = String.valueOf(num).toCharArray();
        int[] last = new int[10];
        for (int i = 0; i < d.length; i++) last[d[i] - '0'] = i;
        for (int i = 0; i < d.length; i++) {
            for (int big = 9; big > d[i] - '0'; big--) {
                if (last[big] <= i) continue;
                d[last[big]] = d[i];
                d[i] = (char) ('0' + big);
                return Integer.parseInt(new String(d));
            }
        }
        return num;
    }
}
