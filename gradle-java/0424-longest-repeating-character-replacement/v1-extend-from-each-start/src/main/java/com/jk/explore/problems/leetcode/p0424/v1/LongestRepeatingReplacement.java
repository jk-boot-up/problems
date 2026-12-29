package com.jk.explore.problems.leetcode.p0424.v1;

import java.util.*;

public class LongestRepeatingReplacement {

    public int characterReplacement(String s, int k) {
        int best = 0;
        for (int start = 0; start < s.length(); start++) {
            int[] count = new int[26];
            int most = 0;
            for (int end = start; end < s.length(); end++) {
                most = Math.max(most, ++count[s.charAt(end) - 'A']);
                int length = end - start + 1;
                if (length - most > k) break;
                best = Math.max(best, length);
            }
        }
        return best;
    }
}
