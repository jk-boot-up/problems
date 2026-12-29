package com.jk.explore.problems.leetcode.p0541.v1;

import java.util.*;

public class ReverseStringTwo {

    public String reverseStr(String s, int k) {
        StringBuilder out = new StringBuilder();
        for (int from = 0, piece = 0; from < s.length(); from += k, piece++) {
            StringBuilder part = new StringBuilder(s.substring(from, Math.min(from + k, s.length())));
            out.append(piece % 2 == 0 ? part.reverse() : part);
        }
        return out.toString();
    }
}
