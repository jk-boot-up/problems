package com.jk.explore.problems.leetcode.p3090.v2;

import java.util.*;

public class MaxLengthTwoOccurrences {

    public int maximumLengthSubstring(String s) {
        int[] count = new int[26];
        int best = 0;
        for (int from = 0, to = 0; to < s.length(); to++) {
            int c = s.charAt(to) - 'a';
            count[c]++;
            while (count[c] > 2) count[s.charAt(from++) - 'a']--;
            best = Math.max(best, to - from + 1);
        }
        return best;
    }
}
