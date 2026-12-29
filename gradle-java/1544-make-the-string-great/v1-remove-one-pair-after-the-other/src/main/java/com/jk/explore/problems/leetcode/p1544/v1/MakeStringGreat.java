package com.jk.explore.problems.leetcode.p1544.v1;

import java.util.*;

public class MakeStringGreat {

    public String makeGood(String s) {
        StringBuilder text = new StringBuilder(s);
        int i = 1;
        while (i < text.length()) {
            if (Math.abs(text.charAt(i) - text.charAt(i - 1)) == 32) {
                text.delete(i - 1, i + 1);
                i = 1;
            } else {
                i++;
            }
        }
        return text.toString();
    }
}
