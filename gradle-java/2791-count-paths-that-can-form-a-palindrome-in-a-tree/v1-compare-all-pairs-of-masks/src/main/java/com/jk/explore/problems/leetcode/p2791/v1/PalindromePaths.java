package com.jk.explore.problems.leetcode.p2791.v1;

import java.util.List;

public class PalindromePaths {

    public long countPalindromePaths(List<Integer> parent, String s) {
        int n = parent.size();
        int[] mask = new int[n];
        long pairs = 0;
        for (int i = 0; i < n; i++) {
            for (int v = i; v > 0; v = parent.get(v)) mask[i] ^= 1 << s.charAt(v) - 'a';
            for (int j = 0; j < i; j++) {
                int odd = mask[i] ^ mask[j];
                if ((odd & odd - 1) == 0) pairs++;
            }
        }
        return pairs;
    }
}
