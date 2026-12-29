package com.jk.explore.problems.leetcode.p1876.v2;

import java.util.*;

public class GoodSubstringsOfThree {

    public int countGoodSubstrings(String s) {
        int good = 0;
        for (int i = 2; i < s.length(); i++) {
            char a = s.charAt(i - 2), b = s.charAt(i - 1), c = s.charAt(i);
            if (a != b && b != c && a != c) good++;
        }
        return good;
    }
}
