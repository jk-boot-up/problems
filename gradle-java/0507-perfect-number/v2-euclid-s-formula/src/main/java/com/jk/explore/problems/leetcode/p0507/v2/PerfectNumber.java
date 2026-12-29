package com.jk.explore.problems.leetcode.p0507.v2;

import java.util.*;

public class PerfectNumber {

    public boolean checkPerfectNumber(int num) {
        for (int p : new int[]{2, 3, 5, 7, 13})
            if ((1 << p - 1) * ((1 << p) - 1) == num) return true;
        return false;
    }
}
