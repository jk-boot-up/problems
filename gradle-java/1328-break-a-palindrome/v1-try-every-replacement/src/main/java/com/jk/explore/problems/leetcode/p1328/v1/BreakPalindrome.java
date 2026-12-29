package com.jk.explore.problems.leetcode.p1328.v1;

import java.util.*;

public class BreakPalindrome {

    public String breakPalindrome(String palindrome) {
        String best = "";
        for (int i = 0; i < palindrome.length(); i++) {
            for (char c = 'a'; c <= 'b'; c++) {
                StringBuilder b = new StringBuilder(palindrome);
                b.setCharAt(i, c);
                String s = b.toString();
                if (s.equals(b.reverse().toString())) continue;
                if (best.isEmpty() || s.compareTo(best) < 0) best = s;
            }
        }
        return best;
    }
}
