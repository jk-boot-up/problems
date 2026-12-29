package com.jk.explore.problems.leetcode.p1400.v2;

import java.util.*;

public class KPalindromeStrings {

    public boolean canConstruct(String s, int k) {
        int odd = 0;
        for (char c : s.toCharArray()) odd ^= 1 << c - 'a';
        return Integer.bitCount(odd) <= k && k <= s.length();
    }
}
