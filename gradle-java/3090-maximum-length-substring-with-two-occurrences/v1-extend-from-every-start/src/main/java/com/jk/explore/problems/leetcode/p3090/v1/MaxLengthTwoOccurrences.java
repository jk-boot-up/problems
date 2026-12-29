package com.jk.explore.problems.leetcode.p3090.v1;

import java.util.*;

public class MaxLengthTwoOccurrences {

    public int maximumLengthSubstring(String s) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            int[] count = new int[26];
            int j = i;
            while (j < s.length() && ++count[s.charAt(j) - 'a'] <= 2) j++;
            best = Math.max(best, j - i);
        }
        return best;
    }
}
