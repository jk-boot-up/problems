package com.jk.explore.problems.leetcode.p0516.v1;

import java.util.*;

public class LongestPalindromicSubsequence {

    public int longestPalindromeSubseq(String s) {
        return longest(s, 0, s.length() - 1);
    }

    private int longest(String s, int i, int j) {
        if (i > j) return 0;
        if (i == j) return 1;
        if (s.charAt(i) == s.charAt(j)) return longest(s, i + 1, j - 1) + 2;
        return Math.max(longest(s, i + 1, j), longest(s, i, j - 1));
    }
}
