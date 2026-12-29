package com.jk.explore.problems.leetcode.p1760.v2;

import java.util.*;

public class MinimumBagLimit {

    public int minimumSize(int[] nums, int maxOperations) {
        int lo = 1, hi = 1;
        for (int x : nums) hi = Math.max(hi, x);
        while (lo < hi) {
            int limit = lo + (hi - lo) / 2;
            long operations = 0;
            for (int x : nums) operations += (x - 1) / limit;
            if (operations <= maxOperations) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
}
