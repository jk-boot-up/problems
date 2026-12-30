package com.jk.explore.problems.leetcode.p2434.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class RobotWithString {

    public String robotWithString(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        StringBuilder paper = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            stack.push(s.charAt(i));
            char min = '{'; // just after 'z'
            for (int j = i + 1; j < s.length(); j++) min = (char) Math.min(min, s.charAt(j));
            while (!stack.isEmpty() && stack.peek() <= min) paper.append(stack.pop());
        }
        return paper.toString();
    }
}
