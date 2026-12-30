package com.jk.explore.problems.leetcode.p0921.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class MinAddParentheses {

    public int minAddToMakeValid(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == ')' && !stack.isEmpty() && stack.peek() == '(') stack.pop();
            else stack.push(c);
        }
        return stack.size();
    }
}
