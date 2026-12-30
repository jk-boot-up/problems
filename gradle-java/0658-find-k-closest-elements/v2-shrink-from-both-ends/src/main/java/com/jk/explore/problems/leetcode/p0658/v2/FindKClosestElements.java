package com.jk.explore.problems.leetcode.p0658.v2;

import java.util.ArrayList;
import java.util.List;

public class FindKClosestElements {

    public List<Integer> findClosestElements(int[] arr, int k, int x) {
        int left = 0, right = arr.length - 1;
        while (right - left >= k) {
            if (Math.abs(arr[left] - x) > Math.abs(arr[right] - x)) left++;
            else right--;
        }
        List<Integer> out = new ArrayList<>();
        for (int i = left; i <= right; i++) out.add(arr[i]);
        return out;
    }
}
