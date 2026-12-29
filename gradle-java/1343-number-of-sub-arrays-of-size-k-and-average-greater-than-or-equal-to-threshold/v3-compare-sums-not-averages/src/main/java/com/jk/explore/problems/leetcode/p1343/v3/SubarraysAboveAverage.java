package com.jk.explore.problems.leetcode.p1343.v3;

import java.util.*;

public class SubarraysAboveAverage {

    public int numOfSubarrays(int[] arr, int k, int threshold) {
        int sum = -k * threshold, count = 0;
        for (int i = 0; i < arr.length; i++) {
            sum += arr[i];
            if (i >= k) sum -= arr[i - k];
            if (i >= k - 1 && sum >= 0) count++;
        }
        return count;
    }
}
