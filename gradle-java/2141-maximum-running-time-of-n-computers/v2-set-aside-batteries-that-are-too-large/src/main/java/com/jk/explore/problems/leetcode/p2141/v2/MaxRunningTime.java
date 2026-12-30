package com.jk.explore.problems.leetcode.p2141.v2;

import java.util.Arrays;

public class MaxRunningTime {

    public long maxRunTime(int n, int[] batteries) {
        Arrays.sort(batteries);
        long sum = 0;
        for (int b : batteries) sum += b;
        for (int i = batteries.length - 1; batteries[i] > sum / n; i--) {
            sum -= batteries[i];
            n--;
        }
        return sum / n;
    }
}
