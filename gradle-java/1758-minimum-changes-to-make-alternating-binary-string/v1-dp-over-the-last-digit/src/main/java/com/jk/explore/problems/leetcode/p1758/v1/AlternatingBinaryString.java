package com.jk.explore.problems.leetcode.p1758.v1;

import java.util.*;

public class AlternatingBinaryString {

    public int minOperations(String s) {
        int zero = 0, one = 0;
        for (char c : s.toCharArray()) {
            int nextZero = one + (c == '0' ? 0 : 1), nextOne = zero + (c == '1' ? 0 : 1);
            zero = nextZero;
            one = nextOne;
        }
        return Math.min(zero, one);
    }
}
