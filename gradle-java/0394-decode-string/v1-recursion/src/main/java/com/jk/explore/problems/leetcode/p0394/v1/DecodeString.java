package com.jk.explore.problems.leetcode.p0394.v1;

import java.util.*;

public class DecodeString {

    private String s;
    private int pos;

    public String decodeString(String s) {
        this.s = s;
        pos = 0;
        return decode();
    }

    private String decode() {
        StringBuilder out = new StringBuilder();
        while (pos < s.length() && s.charAt(pos) != ']') {
            if (!Character.isDigit(s.charAt(pos))) {
                out.append(s.charAt(pos++));
                continue;
            }
            int count = 0;
            while (s.charAt(pos) != '[') count = 10 * count + s.charAt(pos++) - '0';
            pos++; // [
            String inner = decode();
            pos++; // ]
            out.append(inner.repeat(count));
        }
        return out.toString();
    }
}
