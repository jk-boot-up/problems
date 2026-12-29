package com.jk.explore.problems.leetcode.p1758.v2;

import java.util.*;

public class AlternatingBinaryString {

    public int minOperations(String s) {
        int wrong = 0;
        for (int i = 0; i < s.length(); i++) if (s.charAt(i) - '0' != i % 2) wrong++;
        return Math.min(wrong, s.length() - wrong);
    }
}
