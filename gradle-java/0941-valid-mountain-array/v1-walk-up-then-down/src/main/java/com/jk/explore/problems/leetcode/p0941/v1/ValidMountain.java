package com.jk.explore.problems.leetcode.p0941.v1;

import java.util.*;

public class ValidMountain {

    public boolean validMountainArray(int[] arr) {
        int i = 0, last = arr.length - 1;
        while (i < last && arr[i] < arr[i + 1]) i++;
        if (i == 0 || i == last) return false;
        while (i < last && arr[i] > arr[i + 1]) i++;
        return i == last;
    }
}
