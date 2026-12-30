package com.jk.explore.problems.leetcode.p1048.v2;

import java.util.Arrays;
import java.util.Comparator;

public class LongestStringChain {

    public int longestStrChain(String[] words) {
        String[] w = words.clone();
        Arrays.sort(w, Comparator.comparingInt(String::length));
        MyHashMap<String, Integer> chain = new MyHashMap<>();
        int best = 0;
        for (String s : w) {
            int len = 1;
            for (int i = 0; i < s.length(); i++)
                len = Math.max(len, chain.getOrDefault(s.substring(0, i) + s.substring(i + 1), 0) + 1);
            chain.put(s, len);
            best = Math.max(best, len);
        }
        return best;
    }
}
