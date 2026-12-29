package com.jk.explore.problems.leetcode.p1877.v1;

import java.util.*;

public class MinimizeMaxPairSum {

    public int minPairSum(int[] nums) {
        int max = 0, worst = 0;
        for (int x : nums) max = Math.max(max, x);
        int[] count = new int[max + 1];
        for (int x : nums) count[x]++;
        for (int lo = 0, hi = max; lo <= hi; ) {
            if (count[lo] == 0) lo++;
            else if (count[hi] == 0) hi--;
            else {
                worst = Math.max(worst, lo + hi);
                int pairs = lo == hi ? count[lo] : Math.min(count[lo], count[hi]);
                count[lo] -= pairs;
                if (lo != hi) count[hi] -= pairs;
            }
        }
        return worst;
    }
}
