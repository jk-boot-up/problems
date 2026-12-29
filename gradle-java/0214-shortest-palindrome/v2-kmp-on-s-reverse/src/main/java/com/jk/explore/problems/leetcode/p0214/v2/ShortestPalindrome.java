package com.jk.explore.problems.leetcode.p0214.v2;

import java.util.*;

public class ShortestPalindrome {

    public String shortestPalindrome(String s) {
        String reversed = new StringBuilder(s).reverse().toString(), t = s + "#" + reversed;
        int[] fail = new int[t.length()];
        for (int i = 1, k = 0; i < t.length(); i++) {
            while (k > 0 && t.charAt(i) != t.charAt(k)) k = fail[k - 1];
            if (t.charAt(i) == t.charAt(k)) k++;
            fail[i] = k;
        }
        return reversed.substring(0, s.length() - fail[t.length() - 1]) + s;
    }
}
