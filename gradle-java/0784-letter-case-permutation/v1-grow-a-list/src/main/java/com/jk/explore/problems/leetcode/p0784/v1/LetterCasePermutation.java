package com.jk.explore.problems.leetcode.p0784.v1;

import java.util.ArrayList;
import java.util.List;

public class LetterCasePermutation {

    public List<String> letterCasePermutation(String s) {
        List<String> out = List.of("");
        for (char c : s.toCharArray()) {
            List<String> next = new ArrayList<>();
            for (String t : out) {
                next.add(t + Character.toLowerCase(c));
                if (Character.isLetter(c)) next.add(t + Character.toUpperCase(c));
            }
            out = next;
        }
        return out;
    }
}
