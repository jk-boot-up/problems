package com.jk.explore.problems.leetcode.p2131.v1;

import java.util.*;

public class PalindromeFromWords {

    public int longestPalindrome(String[] words) {
        int n = words.length, length = 0, middle = 0;
        boolean[] used = new boolean[n];
        for (int i = 0; i < n; i++) {
            if (used[i]) continue;
            String w = words[i];
            for (int j = i + 1; j < n && !used[i]; j++) {
                if (used[j] || w.charAt(0) != words[j].charAt(1) || w.charAt(1) != words[j].charAt(0)) continue;
                used[i] = used[j] = true;
                length += 4;
            }
            if (!used[i] && w.charAt(0) == w.charAt(1)) middle = 2;
        }
        return length + middle;
    }
}
