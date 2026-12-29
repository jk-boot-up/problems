package com.jk.explore.problems.leetcode.p0845.v2;

import java.util.*;

public class LongestMountain {

    public int longestMountain(int[] arr) {
        int best = 0, foot = 0;
        while (foot + 1 < arr.length) {
            int peak = foot;
            while (peak + 1 < arr.length && arr[peak] < arr[peak + 1]) peak++;
            int end = peak;
            while (end + 1 < arr.length && arr[end] > arr[end + 1]) end++;
            if (peak > foot && end > peak) best = Math.max(best, end - foot + 1);
            foot = Math.max(end, foot + 1);
        }
        return best;
    }
}
