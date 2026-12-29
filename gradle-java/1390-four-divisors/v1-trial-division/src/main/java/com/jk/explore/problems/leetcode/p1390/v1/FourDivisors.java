package com.jk.explore.problems.leetcode.p1390.v1;

import java.util.*;

public class FourDivisors {

    public int sumFourDivisors(int[] nums) {
        int total = 0;
        for (int x : nums) {
            int pairs = 0, sum = 1 + x;
            for (int d = 2; d * d <= x && pairs < 2; d++) {
                if (x % d != 0) continue;
                pairs += d * d == x ? 2 : 1; // a square root would give an odd number of divisors
                sum += d + x / d;
            }
            if (pairs == 1) total += sum;
        }
        return total;
    }
}
