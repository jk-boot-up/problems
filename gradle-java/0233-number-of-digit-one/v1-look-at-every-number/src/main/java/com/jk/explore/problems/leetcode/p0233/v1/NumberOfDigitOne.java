package com.jk.explore.problems.leetcode.p0233.v1;

import java.util.*;

public class NumberOfDigitOne {

    public int countDigitOne(int n) {
        int count = 0;
        for (int i = 1; i <= n; i++)
            for (int x = i; x > 0; x /= 10) if (x % 10 == 1) count++;
        return count;
    }
}
