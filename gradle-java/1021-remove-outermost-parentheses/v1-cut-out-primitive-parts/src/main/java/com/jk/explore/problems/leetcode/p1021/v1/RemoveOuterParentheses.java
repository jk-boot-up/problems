package com.jk.explore.problems.leetcode.p1021.v1;

import java.util.*;

public class RemoveOuterParentheses {

    public String removeOuterParentheses(String s) {
        StringBuilder out = new StringBuilder();
        for (int from = 0, i = 0, balance = 0; i < s.length(); i++) {
            balance += s.charAt(i) == '(' ? 1 : -1;
            if (balance > 0) continue;
            out.append(s, from + 1, i);
            from = i + 1;
        }
        return out.toString();
    }
}
