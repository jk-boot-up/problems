package com.jk.explore.problems.leetcode.p1385.v1;

import java.util.*;

public class DistanceValue {

    public int findTheDistanceValue(int[] arr1, int[] arr2, int d) {
        int count = 0;
        for (int x : arr1) {
            int j = 0;
            while (j < arr2.length && Math.abs(x - arr2[j]) > d) j++;
            if (j == arr2.length) count++;
        }
        return count;
    }
}
