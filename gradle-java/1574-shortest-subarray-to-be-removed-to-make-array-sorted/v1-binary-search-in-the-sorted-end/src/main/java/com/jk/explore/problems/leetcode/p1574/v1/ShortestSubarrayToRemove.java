package com.jk.explore.problems.leetcode.p1574.v1;

import java.util.*;

public class ShortestSubarrayToRemove {

    public int findLengthOfShortestSubarray(int[] arr) {
        int n = arr.length, start = n - 1;
        while (start > 0 && arr[start - 1] <= arr[start]) start--;
        int best = start;
        for (int left = 0; left < start && (left == 0 || arr[left - 1] <= arr[left]); left++) {
            int lo = start, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (arr[mid] >= arr[left]) hi = mid;
                else lo = mid + 1;
            }
            best = Math.min(best, lo - left - 1);
        }
        return best;
    }
}
