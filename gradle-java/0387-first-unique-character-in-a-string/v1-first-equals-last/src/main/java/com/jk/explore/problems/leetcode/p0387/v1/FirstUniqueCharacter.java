package com.jk.explore.problems.leetcode.p0387.v1;

import java.util.*;

public class FirstUniqueCharacter {

    public int firstUniqChar(String s) {
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (s.indexOf(c) == s.lastIndexOf(c)) return i;
        }
        return -1;
    }
}
