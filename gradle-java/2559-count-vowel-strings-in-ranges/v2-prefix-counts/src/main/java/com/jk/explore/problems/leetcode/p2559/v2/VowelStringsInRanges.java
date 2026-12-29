package com.jk.explore.problems.leetcode.p2559.v2;

import java.util.*;

public class VowelStringsInRanges {

    public int[] vowelStrings(String[] words, int[][] queries) {
        int[] count = new int[words.length + 1];
        for (int i = 0; i < words.length; i++) {
            String w = words[i];
            boolean good = isVowel(w.charAt(0)) && isVowel(w.charAt(w.length() - 1));
            count[i + 1] = count[i] + (good ? 1 : 0);
        }
        int[] answer = new int[queries.length];
        for (int q = 0; q < queries.length; q++) answer[q] = count[queries[q][1] + 1] - count[queries[q][0]];
        return answer;
    }

    private boolean isVowel(char c) {
        return "aeiou".indexOf(c) >= 0;
    }
}
