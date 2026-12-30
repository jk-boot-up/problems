package com.jk.explore.problems.leetcode.p0917.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class ReverseOnlyLetters {

    public String reverseOnlyLetters(String s) {
        Deque<Character> letters = new ArrayDeque<>();
        for (char c : s.toCharArray()) if (Character.isLetter(c)) letters.push(c);
        StringBuilder out = new StringBuilder();
        for (char c : s.toCharArray()) out.append(Character.isLetter(c) ? letters.pop() : c);
        return out.toString();
    }
}
