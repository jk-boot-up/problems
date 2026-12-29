package com.jk.explore.problems.leetcode.p1392.v3;

import java.util.*;

public class HappyPrefix {

    public String longestPrefix(String s) {
        int[] border = new int[s.length()];
        for (int i = 1, length = 0; i < s.length(); i++) {
            while (length > 0 && s.charAt(i) != s.charAt(length)) length = border[length - 1];
            if (s.charAt(i) == s.charAt(length)) length++;
            border[i] = length;
        }
        return s.substring(0, border[s.length() - 1]);
    }
}
