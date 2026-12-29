package com.jk.explore.problems.leetcode.p1343.v2;

import java.util.*;

public class SubarraysAboveAverage {

    public int numOfSubarrays(int[] arr, int k, int threshold) {
        int[] prefix = new int[arr.length + 1];
        for (int i = 0; i < arr.length; i++) prefix[i + 1] = prefix[i] + arr[i];
        int count = 0;
        for (int i = k; i <= arr.length; i++) if (prefix[i] - prefix[i - k] >= k * threshold) count++;
        return count;
    }
}
