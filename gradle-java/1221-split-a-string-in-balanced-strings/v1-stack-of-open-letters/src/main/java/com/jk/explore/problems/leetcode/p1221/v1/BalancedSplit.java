package com.jk.explore.problems.leetcode.p1221.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class BalancedSplit {

    public int balancedStringSplit(String s) {
        Deque<Character> open = new ArrayDeque<>();
        int parts = 0;
        for (char c : s.toCharArray()) {
            if (open.isEmpty() || open.peek() == c) open.push(c);
            else open.pop();
            if (open.isEmpty()) parts++;
        }
        return parts;
    }
}
