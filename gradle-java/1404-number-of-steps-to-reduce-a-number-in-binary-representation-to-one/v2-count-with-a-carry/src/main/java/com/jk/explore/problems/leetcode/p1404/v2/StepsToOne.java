package com.jk.explore.problems.leetcode.p1404.v2;

import java.util.*;

public class StepsToOne {

    public int numSteps(String s) {
        int steps = 0, carry = 0;
        for (int i = s.length() - 1; i > 0; i--) {
            if (s.charAt(i) - '0' + carry == 1) {
                steps += 2;
                carry = 1;
            } else steps++;
        }
        return steps + carry;
    }
}
