package com.jk.explore.problems.leetcode.p3356.v1;

import java.util.*;

public class ZeroArrayTwo {

    public int minZeroArray(int[] nums, int[][] queries) {
        int lo = 0, hi = queries.length;
        if (!enough(nums, queries, hi)) return -1;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (enough(nums, queries, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean enough(int[] nums, int[][] queries, int k) {
        long[] change = new long[nums.length + 1];
        for (int i = 0; i < k; i++) {
            change[queries[i][0]] += queries[i][2];
            change[queries[i][1] + 1] -= queries[i][2];
        }
        long active = 0;
        for (int i = 0; i < nums.length; i++) if ((active += change[i]) < nums[i]) return false;
        return true;
    }
}
