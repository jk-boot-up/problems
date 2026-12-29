package com.jk.explore.problems.leetcode.p0541.v2;

import java.util.*;

public class ReverseStringTwo {

    public String reverseStr(String s, int k) {
        char[] c = s.toCharArray();
        for (int from = 0; from < c.length; from += 2 * k) {
            for (int i = from, j = Math.min(from + k, c.length) - 1; i < j; i++, j--) {
                char t = c[i];
                c[i] = c[j];
                c[j] = t;
            }
        }
        return new String(c);
    }
}
