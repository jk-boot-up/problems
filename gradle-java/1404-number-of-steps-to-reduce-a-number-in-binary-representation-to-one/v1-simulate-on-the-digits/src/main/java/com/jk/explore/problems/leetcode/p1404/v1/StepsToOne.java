package com.jk.explore.problems.leetcode.p1404.v1;

import java.util.*;

public class StepsToOne {

    public int numSteps(String s) {
        StringBuilder b = new StringBuilder(s);
        int steps = 0;
        for (; b.length() > 1; steps++) {
            if (b.charAt(b.length() - 1) == '0') {
                b.setLength(b.length() - 1);
                continue;
            }
            int i = b.length() - 1;
            while (i >= 0 && b.charAt(i) == '1') b.setCharAt(i--, '0');
            if (i >= 0) b.setCharAt(i, '1');
            else b.insert(0, '1');
        }
        return steps;
    }
}
