package com.jk.explore.problems.leetcode.p1394.v1;

import java.util.Arrays;

public class LuckyInteger {

    public int findLucky(int[] arr) {
        int[] a = arr.clone();
        Arrays.sort(a);
        for (int end = a.length - 1; end >= 0; ) {
            int start = end;
            while (start >= 0 && a[start] == a[end]) start--;
            if (end - start == a[end]) return a[end];
            end = start;
        }
        return -1;
    }
}
