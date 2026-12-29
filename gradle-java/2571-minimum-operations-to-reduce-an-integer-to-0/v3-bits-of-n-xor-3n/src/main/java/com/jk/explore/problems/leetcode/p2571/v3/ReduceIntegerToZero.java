package com.jk.explore.problems.leetcode.p2571.v3;

import java.util.*;

public class ReduceIntegerToZero {

    public int minOperations(int n) {
        return Integer.bitCount(n ^ 3 * n);
    }
}
