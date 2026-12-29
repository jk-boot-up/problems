package com.jk.explore.problems.leetcode.p1047.v1;

import java.util.*;

public class RemoveAdjacentDuplicates {

    public String removeDuplicates(String s) {
        StringBuilder text = new StringBuilder(s);
        int i = 1;
        while (i < text.length()) {
            if (text.charAt(i) == text.charAt(i - 1)) {
                text.delete(i - 1, i + 1);
                i = 1;
            } else {
                i++;
            }
        }
        return text.toString();
    }
}
