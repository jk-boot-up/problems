package com.jk.explore.problems.leetcode.p1249.v2;

import java.util.*;

public class MinRemoveToMakeValid {

    public String minRemoveToMakeValid(String s) {
        return pass(pass(s, '(', ')'), ')', '(');
    }

    private String pass(String text, char partner, char bracket) {
        StringBuilder out = new StringBuilder();
        int open = 0;
        for (char c : text.toCharArray()) {
            if (c == bracket && open == 0) continue;
            if (c == partner) open++;
            if (c == bracket) open--;
            out.append(c);
        }
        return out.reverse().toString();
    }
}
