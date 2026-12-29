package com.jk.explore.problems.leetcode.p2468.v2;

import java.util.*;

public class SplitMessage {

    public String[] splitMessage(String message, int limit) {
        int parts = 0, digits = 0; // digits of all numbers 1 .. parts
        while (true) {
            parts++;
            int length = String.valueOf(parts).length();
            digits += length;
            if (3 + 2 * length >= limit) return new String[0];
            if (parts * (limit - 3 - length) - digits >= message.length()) break;
        }
        String[] out = new String[parts];
        for (int i = 1, from = 0; i <= parts; i++) {
            String suffix = "<" + i + "/" + parts + ">";
            int to = Math.min(message.length(), from + limit - suffix.length());
            out[i - 1] = message.substring(from, to) + suffix;
            from = to;
        }
        return out;
    }
}
