package com.jk.explore.problems.leetcode.p1930.v1;

import java.util.*;

public class PalindromicSubsequences {

    public int countPalindromicSubsequence(String s) {
        int total = 0;
        for (char c = 'a'; c <= 'z'; c++) {
            int first = s.indexOf(c), last = s.lastIndexOf(c), middle = 0;
            for (int i = first + 1; i < last; i++) middle |= 1 << s.charAt(i) - 'a';
            total += Integer.bitCount(middle);
        }
        return total;
    }
}
