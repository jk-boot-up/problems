package com.jk.explore.problems.leetcode.p0859.v2;

import java.util.*;

public class BuddyStrings {

    public boolean buddyStrings(String s, String goal) {
        if (s.length() != goal.length()) return false;
        int first = -1, different = 0, seen = 0;
        boolean twice = false;
        for (int i = 0; i < s.length(); i++) {
            int bit = 1 << s.charAt(i) - 'a';
            twice |= (seen & bit) != 0;
            seen |= bit;
            if (s.charAt(i) == goal.charAt(i)) continue;
            if (++different == 1) first = i;
            else if (different > 2 || s.charAt(i) != goal.charAt(first) || s.charAt(first) != goal.charAt(i)) return false;
        }
        return different == 2 || different == 0 && twice;
    }
}
