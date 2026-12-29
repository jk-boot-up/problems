package com.jk.explore.problems.leetcode.p0844.v1;

import java.util.*;

public class BackspaceStringCompare {

    public boolean backspaceCompare(String s, String t) {
        return typed(s).equals(typed(t));
    }

    private String typed(String text) {
        StringBuilder out = new StringBuilder();
        for (char c : text.toCharArray()) {
            if (c != '#') out.append(c);
            else if (!out.isEmpty()) out.deleteCharAt(out.length() - 1);
        }
        return out.toString();
    }
}
