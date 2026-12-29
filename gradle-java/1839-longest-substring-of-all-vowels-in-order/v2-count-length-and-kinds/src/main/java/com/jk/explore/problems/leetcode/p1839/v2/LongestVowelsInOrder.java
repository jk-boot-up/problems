package com.jk.explore.problems.leetcode.p1839.v2;

import java.util.*;

public class LongestVowelsInOrder {

    public int longestBeautifulSubstring(String word) {
        int best = 0, length = 1, kinds = 1;
        for (int i = 1; i < word.length(); i++) {
            char last = word.charAt(i - 1), c = word.charAt(i);
            if (c < last) length = kinds = 0;
            length++;
            if (c != last) kinds++;
            if (kinds == 5) best = Math.max(best, length);
        }
        return best;
    }
}
