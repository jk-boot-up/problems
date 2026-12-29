package com.jk.explore.problems.leetcode.p2384.v2;

import java.util.*;

public class LargestPalindrome {

    public String largestPalindromic(String num) {
        int[] count = new int[10];
        for (char c : num.toCharArray()) count[c - '0']++;
        StringBuilder half = new StringBuilder();
        int middle = -1;
        for (int d = 9; d >= 0; d--) {
            if (middle < 0 && count[d] % 2 == 1) middle = d;
            if (d > 0 || !half.isEmpty()) half.append(String.valueOf(d).repeat(count[d] / 2));
        }
        String left = half.toString(), right = half.reverse().toString();
        String result = left + (middle < 0 ? "" : middle) + right;
        return result.isEmpty() ? "0" : result;
    }
}
