package com.jk.explore.problems.leetcode.p1015.v2;

import java.util.*;

public class SmallestRepunit {

    public int smallestRepunitDivByK(int k) {
        if (k % 2 == 0 || k % 5 == 0) return -1;
        int remainder = 1 % k, length = 1;
        while (remainder != 0) {
            remainder = (10 * remainder + 1) % k;
            length++;
        }
        return length;
    }
}
