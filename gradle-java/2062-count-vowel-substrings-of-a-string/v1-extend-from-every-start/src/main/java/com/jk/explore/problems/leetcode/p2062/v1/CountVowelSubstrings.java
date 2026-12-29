package com.jk.explore.problems.leetcode.p2062.v1;

import java.util.*;

public class CountVowelSubstrings {

    public int countVowelSubstrings(String word) {
        int total = 0;
        for (int i = 0; i < word.length(); i++) {
            int mask = 0;
            for (int j = i; j < word.length(); j++) {
                int v = "aeiou".indexOf(word.charAt(j));
                if (v < 0) break;
                mask |= 1 << v;
                if (mask == 31) total++;
            }
        }
        return total;
    }
}
