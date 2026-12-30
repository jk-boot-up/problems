package com.jk.explore.problems.leetcode.p2696.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class MinimumLengthAfterRemoval {

    public int minLength(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            boolean pair = !stack.isEmpty() && (c == 'B' && stack.peek() == 'A' || c == 'D' && stack.peek() == 'C');
            if (pair) stack.pop();
            else stack.push(c);
        }
        return stack.size();
    }
}
