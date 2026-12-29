package com.jk.explore.problems.leetcode.p1392.v2;

import java.util.*;

public class HappyPrefix {

    public String longestPrefix(String s) {
        final long mod = 1_000_000_007, base = 131;
        long prefix = 0, suffix = 0, power = 1;
        int n = s.length(), best = 0;
        for (int length = 1; length < n; length++) {
            prefix = (prefix * base + s.charAt(length - 1)) % mod;
            suffix = (suffix + s.charAt(n - length) * power) % mod;
            power = power * base % mod;
            if (prefix == suffix && s.regionMatches(0, s, n - length, length)) best = length;
        }
        return s.substring(0, best);
    }
}
