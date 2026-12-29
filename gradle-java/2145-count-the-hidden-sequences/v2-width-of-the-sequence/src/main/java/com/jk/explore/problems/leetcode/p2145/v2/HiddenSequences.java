package com.jk.explore.problems.leetcode.p2145.v2;

import java.util.*;

public class HiddenSequences {

    public int numberOfArrays(int[] differences, int lower, int upper) {
        long value = 0, min = 0, max = 0;
        for (int d : differences) {
            value += d;
            min = Math.min(min, value);
            max = Math.max(max, value);
        }
        return (int) Math.max(0, (upper - lower) - (max - min) + 1);
    }
}
