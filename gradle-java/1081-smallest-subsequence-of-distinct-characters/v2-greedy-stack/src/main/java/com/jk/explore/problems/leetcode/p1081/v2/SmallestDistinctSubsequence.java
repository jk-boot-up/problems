package com.jk.explore.problems.leetcode.p1081.v2;

import java.util.*;

public class SmallestDistinctSubsequence {

    public String smallestSubsequence(String s) {
        int[] ahead = new int[26];
        for (char c : s.toCharArray()) ahead[c - 'a']++;
        char[] stack = new char[26];
        int size = 0, used = 0;
        for (char c : s.toCharArray()) {
            ahead[c - 'a']--;
            if ((used >> c - 'a' & 1) == 1) continue;
            while (size > 0 && stack[size - 1] > c && ahead[stack[size - 1] - 'a'] > 0) used ^= 1 << stack[--size] - 'a';
            stack[size++] = c;
            used |= 1 << c - 'a';
        }
        return new String(stack, 0, size);
    }
}
