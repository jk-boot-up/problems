package com.jk.explore.problems.leetcode.p1021.v2;

import java.util.*;

public class RemoveOuterParentheses {

    public String removeOuterParentheses(String s) {
        StringBuilder out = new StringBuilder();
        int depth = 0;
        for (char c : s.toCharArray()) {
            if (c == ')') depth--;
            if (depth > 0) out.append(c);
            if (c == '(') depth++;
        }
        return out.toString();
    }
}
