package com.jk.explore.problems.leetcode.p1482.v2;

import java.util.*;

public class DaysForBouquets {

    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;
        int lo = Integer.MAX_VALUE, hi = 0;
        for (int d : bloomDay) {
            lo = Math.min(lo, d);
            hi = Math.max(hi, d);
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (bouquets(bloomDay, mid, k) >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private int bouquets(int[] bloomDay, int day, int k) {
        int made = 0, row = 0;
        for (int d : bloomDay) {
            row = d <= day ? row + 1 : 0;
            if (row == k) {
                made++;
                row = 0;
            }
        }
        return made;
    }
}
