package com.jk.explore.problems.leetcode.p0845.v1;

import java.util.*;

public class LongestMountain {

    public int longestMountain(int[] arr) {
        int n = arr.length, best = 0;
        int[] up = new int[n], down = new int[n];
        for (int i = 1; i < n; i++) if (arr[i - 1] < arr[i]) up[i] = up[i - 1] + 1;
        for (int i = n - 2; i >= 0; i--) if (arr[i] > arr[i + 1]) down[i] = down[i + 1] + 1;
        for (int i = 0; i < n; i++) if (up[i] > 0 && down[i] > 0) best = Math.max(best, up[i] + down[i] + 1);
        return best;
    }
}
