package com.jk.explore.problems.leetcode.p1639.v2;

import java.util.*;

public class WaysToFormTarget {

    public int numWays(String[] words, String target) {
        int mod = 1_000_000_007, t = target.length();
        long[] ways = new long[t + 1];
        ways[0] = 1;
        for (int column = 0; column < words[0].length(); column++) {
            int[] count = new int[26];
            for (String w : words) count[w.charAt(column) - 'a']++;
            for (int j = Math.min(t, column + 1); j > 0; j--)
                ways[j] = (ways[j] + ways[j - 1] * count[target.charAt(j - 1) - 'a']) % mod;
        }
        return (int) ways[t];
    }
}
