package com.jk.explore.problems.leetcode.p0754.v1;

import java.util.*;

public class ReachNumber {

    public int reachNumber(int target) {
        int t = Math.abs(target), sum = 0, k = 0;
        while (sum < t || (sum - t) % 2 != 0) sum += ++k;
        return k;
    }
}
