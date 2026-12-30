package com.jk.explore.problems.leetcode.p1044.v2;

import java.util.ArrayList;
import java.util.List;

public class LongestDuplicateSubstring {

    private static final long MOD = (1L << 61) - 1, BASE = 911;

    public String longestDupSubstring(String s) {
        int lo = 0, hi = s.length() - 1, start = 0;
        while (lo < hi) {
            int length = (lo + hi + 1) >>> 1, at = duplicate(s, length);
            if (at < 0) hi = length - 1;
            else {
                lo = length;
                start = at;
            }
        }
        return s.substring(start, start + lo);
    }

    private int duplicate(String s, int length) {
        MyHashMap<Long, List<Integer>> starts = new MyHashMap<>();
        long hash = 0, power = 1;
        for (int i = 0; i < length; i++) power = times(power, BASE);
        for (int i = 0; i < s.length(); i++) {
            hash = (times(hash, BASE) + s.charAt(i)) % MOD;
            if (i >= length) hash = (hash - times(power, s.charAt(i - length)) + MOD) % MOD;
            if (i < length - 1) continue;
            int from = i - length + 1;
            List<Integer> same = starts.computeIfAbsent(hash, k -> new ArrayList<>());
            for (int other : same) if (s.regionMatches(from, s, other, length)) return from;
            same.add(from);
        }
        return -1;
    }

    private static long times(long a, long b) {
        long high = Math.multiplyHigh(a, b), low = a * b;
        long sum = (low & MOD) + (high << 3 | low >>> 61);
        return sum >= MOD ? sum - MOD : sum;
    }
}
