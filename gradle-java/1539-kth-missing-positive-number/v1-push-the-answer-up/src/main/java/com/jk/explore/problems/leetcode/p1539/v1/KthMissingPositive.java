package com.jk.explore.problems.leetcode.p1539.v1;

import java.util.*;

public class KthMissingPositive {

    public int findKthPositive(int[] arr, int k) {
        for (int x : arr) {
            if (x > k) break;
            k++;
        }
        return k;
    }
}
