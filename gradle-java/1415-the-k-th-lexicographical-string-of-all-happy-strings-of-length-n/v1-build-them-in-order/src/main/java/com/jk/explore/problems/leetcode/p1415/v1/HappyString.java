package com.jk.explore.problems.leetcode.p1415.v1;

import java.util.*;

public class HappyString {

    private int left;

    public String getHappyString(int n, int k) {
        left = k;
        StringBuilder out = new StringBuilder();
        return build(out, n) ? out.toString() : "";
    }

    private boolean build(StringBuilder out, int n) {
        if (out.length() == n) return --left == 0;
        for (char c = 'a'; c <= 'c'; c++) {
            if (!out.isEmpty() && out.charAt(out.length() - 1) == c) continue;
            out.append(c);
            if (build(out, n)) return true;
            out.setLength(out.length() - 1);
        }
        return false;
    }
}
