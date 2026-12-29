package com.jk.explore.problems.leetcode.p1502.v2;

import java.util.*;

public class ArithmeticProgression {

    public boolean canMakeArithmeticProgression(int[] arr) {
        int n = arr.length, min = arr[0], max = arr[0];
        for (int x : arr) {
            min = Math.min(min, x);
            max = Math.max(max, x);
        }
        if (min == max) return true;
        if ((max - min) % (n - 1) != 0) return false;
        int step = (max - min) / (n - 1);
        for (int i = 0; i < n; ) {
            if ((arr[i] - min) % step != 0) return false;
            int place = (arr[i] - min) / step;
            if (place == i) {
                i++;
                continue;
            }
            if (arr[place] == arr[i]) return false;
            int t = arr[place];
            arr[place] = arr[i];
            arr[i] = t;
        }
        return true;
    }
}
