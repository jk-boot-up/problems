package com.jk.explore.problems.leetcode.p1005.v2;

import java.util.*;

public class SumAfterNegations {

    public int largestSumAfterKNegations(int[] nums, int k) {
        int[] count = new int[201];
        int sum = 0, smallest = 100;
        for (int x : nums) {
            count[x + 100]++;
            sum += x;
            smallest = Math.min(smallest, Math.abs(x));
        }
        for (int x = -100; x < 0 && k > 0; x++) {
            int flips = Math.min(k, count[x + 100]);
            sum -= 2 * x * flips;
            k -= flips;
        }
        return k % 2 == 0 ? sum : sum - 2 * smallest;
    }
}
