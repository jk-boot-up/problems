package com.jk.explore.problems.leetcode.p1802.v1;

import java.util.*;

public class BoundedArrayMaximum {

    public int maxValue(int n, int index, int maxSum) {
        int value = 1, left = index, right = index, rest = maxSum - n;
        while (right - left + 1 < n && rest >= right - left + 1) {
            rest -= right - left + 1;
            value++;
            left = Math.max(0, left - 1);
            right = Math.min(n - 1, right + 1);
        }
        return right - left + 1 == n ? value + rest / n : value;
    }
}
