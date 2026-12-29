package com.jk.explore.problems.leetcode.p0953.v1;

import java.util.*;

public class AlienDictionary {

    public boolean isAlienSorted(String[] words, String order) {
        String last = "";
        for (String word : words) {
            StringBuilder b = new StringBuilder();
            for (char c : word.toCharArray()) b.append((char) ('a' + order.indexOf(c)));
            String now = b.toString();
            if (last.compareTo(now) > 0) return false;
            last = now;
        }
        return true;
    }
}
