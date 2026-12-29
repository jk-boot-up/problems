package com.jk.explore.problems.leetcode.p3356.v2;

import java.util.*;

public class ZeroArrayTwo {

    public int minZeroArray(int[] nums, int[][] queries) {
        int n = nums.length, used = 0;
        long active = 0;
        long[] change = new long[n + 1];
        for (int i = 0; i < n; i++) {
            active += change[i];
            while (active < nums[i]) {
                if (used == queries.length) return -1;
                int[] q = queries[used++];
                if (q[1] < i) continue;
                if (q[0] <= i) active += q[2];
                else change[q[0]] += q[2];
                change[q[1] + 1] -= q[2];
            }
        }
        return used;
    }
}
