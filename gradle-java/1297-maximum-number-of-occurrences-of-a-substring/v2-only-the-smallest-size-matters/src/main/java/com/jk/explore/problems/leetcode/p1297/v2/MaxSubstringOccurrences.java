package com.jk.explore.problems.leetcode.p1297.v2;

import java.util.*;

public class MaxSubstringOccurrences {

    public int maxFreq(String s, int maxLetters, int minSize, int maxSize) {
        MyHashMap<String, Integer> seen = new MyHashMap<>();
        int[] count = new int[128];
        int different = 0, best = 0;
        for (int i = 0; i < s.length(); i++) {
            if (count[s.charAt(i)]++ == 0) different++;
            if (i >= minSize && --count[s.charAt(i - minSize)] == 0) different--;
            if (i >= minSize - 1 && different <= maxLetters)
                best = Math.max(best, seen.merge(s.substring(i - minSize + 1, i + 1), 1, Integer::sum));
        }
        return best;
    }
}
