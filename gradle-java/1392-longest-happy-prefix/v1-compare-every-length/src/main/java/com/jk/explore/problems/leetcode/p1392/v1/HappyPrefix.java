package com.jk.explore.problems.leetcode.p1392.v1;

import java.util.*;

public class HappyPrefix {

    public String longestPrefix(String s) {
        int length = s.length() - 1;
        while (length > 0 && !s.regionMatches(0, s, s.length() - length, length)) length--;
        return s.substring(0, length);
    }
}
