package com.jk.explore.problems.leetcode.p0838.v2;

import java.util.Arrays;

public class PushDominoes {

    public String pushDominoes(String dominoes) {
        char[] d = dominoes.toCharArray();
        int n = d.length;
        for (int left = -1, i = 0; i <= n; i++) {
            if (i < n && d[i] == '.') continue;
            char a = left < 0 ? 'L' : d[left], b = i == n ? 'R' : d[i];
            if (a == b) Arrays.fill(d, left + 1, i, a);
            else if (a == 'R') {
                for (int l = left + 1, r = i - 1; l < r; l++, r--) {
                    d[l] = 'R';
                    d[r] = 'L';
                }
            }
            left = i;
        }
        return new String(d);
    }
}
