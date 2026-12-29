package com.jk.explore.problems.leetcode.p2451.v2;

import java.util.*;

public class OddString {

    public String oddString(String[] words) {
        if (!same(words[0], words[1])) return same(words[0], words[2]) ? words[1] : words[0];
        int i = 2;
        while (same(words[0], words[i])) i++;
        return words[i];
    }

    private boolean same(String a, String b) {
        int shift = a.charAt(0) - b.charAt(0);
        for (int i = 1; i < a.length(); i++) if (a.charAt(i) - b.charAt(i) != shift) return false;
        return true;
    }
}
