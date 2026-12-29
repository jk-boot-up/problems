package com.jk.explore.problems.leetcode.p2571.v2;

import java.util.*;

public class ReduceIntegerToZero {

    public int minOperations(int n) {
        int operations = 0;
        while (n > 0) {
            if (n % 2 == 0) {
                n /= 2;
                continue;
            }
            n += n % 4 == 3 ? 1 : -1;
            operations++;
        }
        return operations;
    }
}
