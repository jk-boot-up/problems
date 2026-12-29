package com.jk.explore.problems.leetcode.p2145.v1;

import java.util.*;

public class HiddenSequences {

    public int numberOfArrays(int[] differences, int lower, int upper) {
        int count = 0;
        for (int start = lower; start <= upper; start++) {
            long value = start;
            boolean inside = true;
            for (int i = 0; i < differences.length && inside; i++) {
                value += differences[i];
                inside = value >= lower && value <= upper;
            }
            if (inside) count++;
        }
        return count;
    }
}
