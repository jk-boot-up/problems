package com.jk.explore.problems.leetcode.p0318.v1;

import java.util.*;

public class MaxProductWordLengths {

    public int maxProduct(String[] words) {
        int best = 0;
        for (int i = 0; i < words.length; i++) {
            for (int j = i + 1; j < words.length; j++) {
                int product = words[i].length() * words[j].length();
                if (product > best && !common(words[i], words[j])) best = product;
            }
        }
        return best;
    }

    private boolean common(String a, String b) {
        for (char c : a.toCharArray()) if (b.indexOf(c) >= 0) return true;
        return false;
    }
}
