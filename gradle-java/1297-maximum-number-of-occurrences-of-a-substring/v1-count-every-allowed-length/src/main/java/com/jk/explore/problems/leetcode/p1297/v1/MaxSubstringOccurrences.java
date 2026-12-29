package com.jk.explore.problems.leetcode.p1297.v1;

import java.util.*;

public class MaxSubstringOccurrences {

    public int maxFreq(String s, int maxLetters, int minSize, int maxSize) {
        MyHashMap<String, Integer> seen = new MyHashMap<>();
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            int letters = 0;
            for (int j = i; j < s.length() && j < i + maxSize; j++) {
                letters |= 1 << s.charAt(j) - 'a';
                if (Integer.bitCount(letters) > maxLetters) break;
                if (j - i + 1 >= minSize) best = Math.max(best, seen.merge(s.substring(i, j + 1), 1, Integer::sum));
            }
        }
        return best;
    }
}
