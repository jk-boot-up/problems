package com.jk.explore.problems.leetcode.p0342.v1;

import java.util.*;

public class PowerOfFour {

    public boolean isPowerOfFour(int n) {
        if (n <= 0) return false;
        while (n % 4 == 0) n /= 4;
        return n == 1;
    }
}
