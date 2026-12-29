package com.jk.explore.problems.leetcode.p1796.v1;

import java.util.*;

public class SecondLargestDigit {

    public int secondHighest(String s) {
        boolean[] seen = new boolean[10];
        for (char c : s.toCharArray()) if (Character.isDigit(c)) seen[c - '0'] = true;
        int d = 9, found = 0;
        for (; d >= 0; d--) if (seen[d] && ++found == 2) break;
        return d;
    }
}
