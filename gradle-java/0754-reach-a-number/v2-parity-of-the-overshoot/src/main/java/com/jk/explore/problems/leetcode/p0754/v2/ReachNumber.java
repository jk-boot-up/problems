package com.jk.explore.problems.leetcode.p0754.v2;

import java.util.*;

public class ReachNumber {

    public int reachNumber(int target) {
        long t = Math.abs(target);
        long k = (long) Math.ceil((Math.sqrt(8.0 * t + 1) - 1) / 2);
        while ((k * (k + 1) / 2 - t) % 2 != 0) k++;
        return (int) k;
    }
}
