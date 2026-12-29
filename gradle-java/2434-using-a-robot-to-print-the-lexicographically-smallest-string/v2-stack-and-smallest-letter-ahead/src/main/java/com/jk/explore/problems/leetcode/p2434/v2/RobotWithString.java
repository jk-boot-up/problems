package com.jk.explore.problems.leetcode.p2434.v2;

import java.util.*;

public class RobotWithString {

    public String robotWithString(String s) {
        int[] left = new int[27];
        for (char c : s.toCharArray()) left[c - 'a']++;
        left[26] = 1;
        StringBuilder stack = new StringBuilder(), paper = new StringBuilder();
        int min = 0;
        for (char c : s.toCharArray()) {
            stack.append(c);
            left[c - 'a']--;
            while (left[min] == 0) min++;
            while (!stack.isEmpty() && stack.charAt(stack.length() - 1) - 'a' <= min) {
                paper.append(stack.charAt(stack.length() - 1));
                stack.setLength(stack.length() - 1);
            }
        }
        return paper.toString();
    }
}
