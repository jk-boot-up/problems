package com.jk.explore.problems.leetcode.p1534.v2;

import java.util.*;

public class GoodTriplets {

    public int countGoodTriplets(int[] arr, int a, int b, int c) {
        int max = 1000, total = 0;
        int[] upTo = new int[max + 2]; // upTo[v + 1]: earlier elements with a value of at most v
        for (int j = 0; j < arr.length; j++) {
            for (int k = j + 1; k < arr.length; k++) {
                if (Math.abs(arr[j] - arr[k]) > b) continue;
                int low = Math.max(0, Math.max(arr[j] - a, arr[k] - c));
                int high = Math.min(max, Math.min(arr[j] + a, arr[k] + c));
                if (low <= high) total += upTo[high + 1] - upTo[low];
            }
            for (int v = arr[j]; v <= max; v++) upTo[v + 1]++;
        }
        return total;
    }
}
