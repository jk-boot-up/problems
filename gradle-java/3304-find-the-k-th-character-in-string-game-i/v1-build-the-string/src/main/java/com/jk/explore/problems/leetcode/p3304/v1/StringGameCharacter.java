package com.jk.explore.problems.leetcode.p3304.v1;

import java.util.*;

public class StringGameCharacter {

    public char kthCharacter(int k) {
        StringBuilder word = new StringBuilder("a");
        while (word.length() < k) {
            for (int i = 0, n = word.length(); i < n; i++) {
                char c = word.charAt(i);
                word.append(c == 'z' ? 'a' : (char) (c + 1));
            }
        }
        return word.charAt(k - 1);
    }
}
