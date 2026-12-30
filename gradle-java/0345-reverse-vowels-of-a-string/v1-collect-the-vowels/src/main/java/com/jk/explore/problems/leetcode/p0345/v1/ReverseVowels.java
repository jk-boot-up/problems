package com.jk.explore.problems.leetcode.p0345.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class ReverseVowels {

    public String reverseVowels(String s) {
        Deque<Character> vowels = new ArrayDeque<>();
        for (char c : s.toCharArray()) if (isVowel(c)) vowels.push(c);
        StringBuilder out = new StringBuilder();
        for (char c : s.toCharArray()) out.append(isVowel(c) ? vowels.pop() : c);
        return out.toString();
    }

    private boolean isVowel(char c) {
        return "aeiouAEIOU".indexOf(c) >= 0;
    }
}
