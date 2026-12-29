package com.jk.explore.problems.leetcode.p1328.v2;

import java.util.*;

public class BreakPalindrome {

    public String breakPalindrome(String palindrome) {
        char[] c = palindrome.toCharArray();
        if (c.length == 1) return "";
        for (int i = 0; i < c.length / 2; i++) {
            if (c[i] == 'a') continue;
            c[i] = 'a';
            return new String(c);
        }
        c[c.length - 1] = 'b';
        return new String(c);
    }
}
