package com.jk.explore.problems.leetcode.p1390.v2;

import java.util.*;

public class FourDivisors {

    public int sumFourDivisors(int[] nums) {
        int max = 0;
        for (int x : nums) max = Math.max(max, x);
        int[] count = new int[max + 1], sum = new int[max + 1];
        for (int d = 1; d <= max; d++) {
            for (int m = d; m <= max; m += d) {
                count[m]++;
                sum[m] += d;
            }
        }
        int total = 0;
        for (int x : nums) if (count[x] == 4) total += sum[x];
        return total;
    }
}
