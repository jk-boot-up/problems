package com.jk.explore.problems.leetcode.p1221.v2;

import java.util.*;

public class BalancedSplit {

    public int balancedStringSplit(String s) {
        int balance = 0, parts = 0;
        for (char c : s.toCharArray()) {
            balance += c == 'L' ? 1 : -1;
            if (balance == 0) parts++;
        }
        return parts;
    }
}
