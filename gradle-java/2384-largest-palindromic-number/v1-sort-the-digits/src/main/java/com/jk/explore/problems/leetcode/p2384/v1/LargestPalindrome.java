package com.jk.explore.problems.leetcode.p2384.v1;

import java.util.Arrays;

public class LargestPalindrome {

    public String largestPalindromic(String num) {
        char[] digits = num.toCharArray();
        Arrays.sort(digits);
        StringBuilder half = new StringBuilder();
        String middle = "";
        for (int i = digits.length - 1; i >= 0; i--) {
            if (i > 0 && digits[i] == digits[i - 1]) {
                if (digits[i] != '0' || !half.isEmpty()) half.append(digits[i]);
                i--;
            } else if (middle.isEmpty()) middle = String.valueOf(digits[i]);
        }
        String left = half.toString(), result = left + middle + half.reverse();
        return result.isEmpty() ? "0" : result;
    }
}
