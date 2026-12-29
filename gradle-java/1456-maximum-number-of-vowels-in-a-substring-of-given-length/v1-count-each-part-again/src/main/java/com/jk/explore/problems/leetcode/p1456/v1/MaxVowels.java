package com.jk.explore.problems.leetcode.p1456.v1;

import java.util.*;

public class MaxVowels {

    public int maxVowels(String s, int k) {
        int best = 0;
        for (int start = 0; start + k <= s.length(); start++) {
            int count = 0;
            for (int i = start; i < start + k; i++) if ("aeiou".indexOf(s.charAt(i)) >= 0) count++;
            best = Math.max(best, count);
        }
        return best;
    }
}
