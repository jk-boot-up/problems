package com.jk.explore.problems.leetcode.p0214.v1;

import java.util.*;

public class ShortestPalindrome {

    public String shortestPalindrome(String s) {
        int end = s.length();
        while (end > 0 && !palindrome(s, end)) end--;
        return new StringBuilder(s.substring(end)).reverse() + s;
    }

    private boolean palindrome(String s, int end) {
        for (int i = 0, j = end - 1; i < j; i++, j--) if (s.charAt(i) != s.charAt(j)) return false;
        return true;
    }
}
