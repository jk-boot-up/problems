package com.jk.explore.problems.leetcode.p3035.v2;

import java.util.Arrays;

public class MaximumPalindromes {

    public int maxPalindromesAfterOperations(String[] words) {
        int[] count = new int[26], need = new int[words.length];
        for (int i = 0; i < words.length; i++) {
            need[i] = words[i].length() / 2;
            for (char c : words[i].toCharArray()) count[c - 'a']++;
        }
        int pairs = 0, made = 0;
        for (int c : count) pairs += c / 2;
        Arrays.sort(need);
        for (int n : need) {
            pairs -= n;
            if (pairs < 0) break;
            made++;
        }
        return made;
    }
}
