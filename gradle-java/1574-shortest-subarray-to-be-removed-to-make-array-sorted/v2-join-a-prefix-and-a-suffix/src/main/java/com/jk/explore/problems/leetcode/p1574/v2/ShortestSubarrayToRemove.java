package com.jk.explore.problems.leetcode.p1574.v2;

import java.util.*;

public class ShortestSubarrayToRemove {

    public int findLengthOfShortestSubarray(int[] arr) {
        int n = arr.length, right = n - 1;
        while (right > 0 && arr[right - 1] <= arr[right]) right--;
        if (right == 0) return 0;
        int best = right;
        for (int left = 0; left < right && (left == 0 || arr[left - 1] <= arr[left]); left++) {
            while (right < n && arr[right] < arr[left]) right++;
            best = Math.min(best, right - left - 1);
        }
        return best;
    }
}
