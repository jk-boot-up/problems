package com.jk.explore.problems.leetcode.p0852.v1;

import java.util.*;

public class PeakIndexInMountain {

    public int peakIndexInMountainArray(int[] arr) {
        int i = 0;
        while (arr[i] < arr[i + 1]) i++;
        return i;
    }
}
