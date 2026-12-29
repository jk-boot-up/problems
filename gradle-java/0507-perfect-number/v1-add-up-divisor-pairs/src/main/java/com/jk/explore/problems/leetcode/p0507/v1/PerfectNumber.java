package com.jk.explore.problems.leetcode.p0507.v1;

import java.util.*;

public class PerfectNumber {

    public boolean checkPerfectNumber(int num) {
        int sum = 1;
        for (int d = 2; d * d <= num; d++) {
            if (num % d != 0) continue;
            sum += d;
            if (d * d != num) sum += num / d;
        }
        return num > 1 && sum == num;
    }
}
