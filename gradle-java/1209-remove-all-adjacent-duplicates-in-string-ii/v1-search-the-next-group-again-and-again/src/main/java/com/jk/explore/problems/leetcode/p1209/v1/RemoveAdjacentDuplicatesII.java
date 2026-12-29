package com.jk.explore.problems.leetcode.p1209.v1;

import java.util.*;

public class RemoveAdjacentDuplicatesII {

    public String removeDuplicates(String s, int k) {
        StringBuilder text = new StringBuilder(s);
        int start;
        while ((start = findGroup(text, k)) >= 0) text.delete(start, start + k);
        return text.toString();
    }

    private int findGroup(StringBuilder text, int k) {
        int run = 0;
        for (int i = 0; i < text.length(); i++) {
            run = i > 0 && text.charAt(i) == text.charAt(i - 1) ? run + 1 : 1;
            if (run == k) return i - k + 1;
        }
        return -1;
    }
}
