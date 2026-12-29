package com.jk.explore.problems.leetcode.p1343.v1;

import java.util.*;

public class SubarraysAboveAverage {

    public int numOfSubarrays(int[] arr, int k, int threshold) {
        int count = 0;
        for (int i = 0; i + k <= arr.length; i++) {
            int sum = 0;
            for (int j = i; j < i + k; j++) sum += arr[j];
            if (sum >= k * threshold) count++;
        }
        return count;
    }
}
