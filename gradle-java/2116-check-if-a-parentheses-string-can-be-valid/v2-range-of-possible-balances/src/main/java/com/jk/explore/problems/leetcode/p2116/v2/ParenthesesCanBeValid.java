package com.jk.explore.problems.leetcode.p2116.v2;

import java.util.*;

public class ParenthesesCanBeValid {

    public boolean canBeValid(String s, String locked) {
        if (s.length() % 2 == 1) return false;
        int low = 0, high = 0;
        for (int i = 0; i < s.length(); i++) {
            boolean free = locked.charAt(i) == '0', open = s.charAt(i) == '(';
            low += open && !free ? 1 : -1;
            high += open || free ? 1 : -1;
            if (high < 0) return false;
            if (low < 0) low += 2;
        }
        return low == 0;
    }
}
