package com.jk.explore.problems.leetcode.p0409.v2;

import java.util.*;

public class LongestPalindrome {

    public int longestPalindrome(String s) {
        MyHashSet<Character> open = new MyHashSet<>();
        int length = 0;
        for (char c : s.toCharArray()) {
            if (open.add(c)) continue;
            open.remove(c);
            length += 2;
        }
        return open.isEmpty() ? length : length + 1;
    }
}
