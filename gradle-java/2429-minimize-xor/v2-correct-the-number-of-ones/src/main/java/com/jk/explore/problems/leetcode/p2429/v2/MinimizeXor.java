package com.jk.explore.problems.leetcode.p2429.v2;

import java.util.*;

public class MinimizeXor {

    public int minimizeXor(int num1, int num2) {
        int x = num1, missing = Integer.bitCount(num2) - Integer.bitCount(num1);
        for (; missing > 0; missing--) x |= x + 1;
        for (; missing < 0; missing++) x &= x - 1;
        return x;
    }
}
