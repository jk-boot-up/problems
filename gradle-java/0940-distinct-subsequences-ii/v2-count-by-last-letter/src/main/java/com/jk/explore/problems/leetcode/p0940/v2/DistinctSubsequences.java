package com.jk.explore.problems.leetcode.p0940.v2;

import java.util.*;

public class DistinctSubsequences {

    public int distinctSubseqII(String s) {
        final int mod = 1_000_000_007;
        long[] ends = new long[26];
        long total = 0;
        for (char c : s.toCharArray()) {
            long now = (total + 1) % mod;
            total = (total + now - ends[c - 'a'] + mod) % mod;
            ends[c - 'a'] = now;
        }
        return (int) total;
    }
}
