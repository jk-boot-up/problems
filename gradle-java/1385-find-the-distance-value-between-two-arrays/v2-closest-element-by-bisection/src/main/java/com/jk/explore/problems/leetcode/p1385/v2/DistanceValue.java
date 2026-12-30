package com.jk.explore.problems.leetcode.p1385.v2;

import java.util.Arrays;

public class DistanceValue {

    public int findTheDistanceValue(int[] arr1, int[] arr2, int d) {
        int[] sorted = arr2.clone();
        Arrays.sort(sorted);
        int count = 0;
        for (int x : arr1) {
            int lo = 0, hi = sorted.length;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (sorted[mid] >= x - d) hi = mid;
                else lo = mid + 1;
            }
            if (lo == sorted.length || sorted[lo] > x + d) count++;
        }
        return count;
    }
}
