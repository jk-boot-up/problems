package com.jk.explore.problems.leetcode.p2131.v2;

import java.util.*;

public class PalindromeFromWords {

    public int longestPalindrome(String[] words) {
        int[][] waiting = new int[26][26];
        int length = 0, twins = 0;
        for (String w : words) {
            int a = w.charAt(0) - 'a', b = w.charAt(1) - 'a';
            if (waiting[b][a] > 0) {
                waiting[b][a]--;
                length += 4;
                if (a == b) twins--;
            } else {
                waiting[a][b]++;
                if (a == b) twins++;
            }
        }
        return length + (twins > 0 ? 2 : 0);
    }
}
