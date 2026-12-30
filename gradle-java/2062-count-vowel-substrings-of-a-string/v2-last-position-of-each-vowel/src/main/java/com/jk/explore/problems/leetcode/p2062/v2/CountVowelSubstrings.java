package com.jk.explore.problems.leetcode.p2062.v2;

import java.util.Arrays;

public class CountVowelSubstrings {

    public int countVowelSubstrings(String word) {
        int[] last = new int[5];
        Arrays.fill(last, -1);
        int runStart = 0, total = 0;
        for (int i = 0; i < word.length(); i++) {
            int v = "aeiou".indexOf(word.charAt(i));
            if (v < 0) {
                runStart = i + 1;
                continue;
            }
            last[v] = i;
            int oldest = i;
            for (int p : last) oldest = Math.min(oldest, p);
            total += Math.max(0, oldest - runStart + 1);
        }
        return total;
    }
}
