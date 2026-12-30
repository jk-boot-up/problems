package com.jk.explore.problems.leetcode.p2116.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class ParenthesesCanBeValid {

    public boolean canBeValid(String s, String locked) {
        if (s.length() % 2 == 1) return false;
        Deque<Integer> open = new ArrayDeque<>(), free = new ArrayDeque<>();
        for (int i = 0; i < s.length(); i++) {
            if (locked.charAt(i) == '0') free.push(i);
            else if (s.charAt(i) == '(') open.push(i);
            else if (!open.isEmpty()) open.pop();
            else if (!free.isEmpty()) free.pop();
            else return false;
        }
        while (!open.isEmpty() && !free.isEmpty() && open.peek() < free.peek()) {
            open.pop();
            free.pop();
        }
        return open.isEmpty();
    }
}
