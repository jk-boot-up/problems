package com.jk.explore.problems.leetcode.p1930.v2;

import java.util.*;

public class PalindromicSubsequences {

    public int countPalindromicSubsequence(String s) {
        int[] count = new int[26], outer = new int[26];
        int left = 0, right = 0;
        for (char c : s.toCharArray()) {
            count[c - 'a']++;
            right |= 1 << c - 'a';
        }
        for (char c : s.toCharArray()) {
            int i = c - 'a';
            if (--count[i] == 0) right &= ~(1 << i);
            outer[i] |= left & right;
            left |= 1 << i;
        }
        int total = 0;
        for (int mask : outer) total += Integer.bitCount(mask);
        return total;
    }
}
