package com.jk.explore.problems.leetcode.p0709.v1;

import java.util.*;

public class ToLowerCase {

    public String toLowerCase(String s) {
        String large = "ABCDEFGHIJKLMNOPQRSTUVWXYZ", small = "abcdefghijklmnopqrstuvwxyz";
        StringBuilder out = new StringBuilder();
        for (char c : s.toCharArray()) {
            int i = large.indexOf(c);
            out.append(i < 0 ? c : small.charAt(i));
        }
        return out.toString();
    }
}
