package com.jk.explore.problems.leetcode.p0696.v1;

import java.util.*;

public class CountBinarySubstrings {

    public int countBinarySubstrings(String s) {
        int total = 0;
        for (int i = 1; i < s.length(); i++) {
            char left = s.charAt(i - 1), right = s.charAt(i);
            if (left == right) continue;
            for (int a = i - 1, b = i; a >= 0 && b < s.length() && s.charAt(a) == left && s.charAt(b) == right; a--, b++) total++;
        }
        return total;
    }
}
