package com.jk.explore.problems.leetcode.p1143.v1;

import java.util.*;

public class LongestCommonSubsequence {

    public int longestCommonSubsequence(String text1, String text2) {
        return longest(text1, text1.length(), text2, text2.length());
    }

    private int longest(String a, int i, String b, int j) {
        if (i == 0 || j == 0) return 0;
        if (a.charAt(i - 1) == b.charAt(j - 1)) return longest(a, i - 1, b, j - 1) + 1;
        return Math.max(longest(a, i - 1, b, j), longest(a, i, b, j - 1));
    }
}
