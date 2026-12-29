package com.jk.explore.problems.leetcode.p1839.v1;

import java.util.*;

public class LongestVowelsInOrder {

    public int longestBeautifulSubstring(String word) {
        int best = 0, n = word.length();
        for (int i = 0; i < n; ) {
            if (word.charAt(i) != 'a') {
                i++;
                continue;
            }
            int start = i, kinds = 0;
            for (char v : "aeiou".toCharArray()) {
                if (i == n || word.charAt(i) != v) break;
                kinds++;
                while (i < n && word.charAt(i) == v) i++;
            }
            if (kinds == 5) best = Math.max(best, i - start);
        }
        return best;
    }
}
