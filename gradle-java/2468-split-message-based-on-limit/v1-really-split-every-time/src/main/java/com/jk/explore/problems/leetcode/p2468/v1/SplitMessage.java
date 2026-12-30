package com.jk.explore.problems.leetcode.p2468.v1;

import java.util.ArrayList;
import java.util.List;

public class SplitMessage {

    public String[] splitMessage(String message, int limit) {
        for (int parts = 1; parts <= message.length(); parts++) {
            List<String> out = new ArrayList<>();
            int from = 0;
            for (int i = 1; i <= parts; i++) {
                String suffix = "<" + i + "/" + parts + ">";
                int space = limit - suffix.length();
                if (space <= 0) return new String[0];
                int to = Math.min(message.length(), from + space);
                out.add(message.substring(from, to) + suffix);
                from = to;
            }
            if (from == message.length()) return out.toArray(new String[0]);
        }
        return new String[0];
    }
}
