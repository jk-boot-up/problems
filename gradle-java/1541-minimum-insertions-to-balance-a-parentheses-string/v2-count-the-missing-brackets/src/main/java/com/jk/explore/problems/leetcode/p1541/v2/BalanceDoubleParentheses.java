package com.jk.explore.problems.leetcode.p1541.v2;

import java.util.*;

public class BalanceDoubleParentheses {

    public int minInsertions(String s) {
        int inserted = 0, needed = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') {
                if (needed % 2 == 1) {
                    inserted++;
                    needed--;
                }
                needed += 2;
            } else if (--needed < 0) {
                inserted++;
                needed = 1;
            }
        }
        return inserted + needed;
    }
}
