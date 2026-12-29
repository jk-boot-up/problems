package com.jk.explore.problems.leetcode.p3035.v1;

import java.util.*;

public class MaximumPalindromes {

    public int maxPalindromesAfterOperations(String[] words) {
        int[] count = new int[26];
        for (String w : words) for (char c : w.toCharArray()) count[c - 'a']++;
        int pairs = 0;
        for (int c : count) pairs += c / 2;
        int[] most = new int[pairs + 1];
        for (String w : words)
            for (int p = pairs; p >= w.length() / 2; p--) most[p] = Math.max(most[p], most[p - w.length() / 2] + 1);
        return most[pairs];
    }
}
