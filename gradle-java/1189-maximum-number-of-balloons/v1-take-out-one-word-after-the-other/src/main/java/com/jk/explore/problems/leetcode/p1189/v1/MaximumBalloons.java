package com.jk.explore.problems.leetcode.p1189.v1;

import java.util.*;

public class MaximumBalloons {

    public int maxNumberOfBalloons(String text) {
        StringBuilder letters = new StringBuilder(text);
        for (int words = 0; ; words++) {
            for (char c : "balloon".toCharArray()) {
                int i = letters.indexOf(String.valueOf(c));
                if (i < 0) return words;
                letters.deleteCharAt(i);
            }
        }
    }
}
