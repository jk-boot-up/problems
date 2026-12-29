package com.jk.explore.problems.leetcode.p0941.v2;

import java.util.*;

public class ValidMountain {

    public boolean validMountainArray(int[] arr) {
        int left = 0, right = arr.length - 1;
        while (left + 1 < arr.length && arr[left] < arr[left + 1]) left++;
        while (right > 0 && arr[right - 1] > arr[right]) right--;
        return left == right && left > 0 && right < arr.length - 1;
    }
}
