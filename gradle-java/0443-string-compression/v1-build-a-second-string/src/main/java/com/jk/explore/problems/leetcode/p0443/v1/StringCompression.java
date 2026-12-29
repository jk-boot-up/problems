package com.jk.explore.problems.leetcode.p0443.v1;

import java.util.*;

public class StringCompression {

    public int compress(char[] chars) {
        StringBuilder out = new StringBuilder();
        int run = 0;
        for (int i = 0; i < chars.length; i++) {
            run++;
            if (i + 1 < chars.length && chars[i + 1] == chars[i]) continue;
            out.append(chars[i]);
            if (run > 1) out.append(run);
            run = 0;
        }
        for (int i = 0; i < out.length(); i++) chars[i] = out.charAt(i);
        return out.length();
    }
}
