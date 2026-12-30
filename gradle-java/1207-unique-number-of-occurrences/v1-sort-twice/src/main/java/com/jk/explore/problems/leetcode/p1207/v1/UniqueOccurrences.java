package com.jk.explore.problems.leetcode.p1207.v1;

import java.util.Arrays;

public class UniqueOccurrences {

    public boolean uniqueOccurrences(int[] arr) {
        Arrays.sort(arr);
        int[] counts = new int[arr.length];
        int groups = 0;
        for (int i = 0; i < arr.length; i++) {
            if (i > 0 && arr[i] != arr[i - 1]) groups++;
            counts[groups]++;
        }
        Arrays.sort(counts, 0, groups + 1);
        for (int i = 1; i <= groups; i++) if (counts[i] == counts[i - 1]) return false;
        return true;
    }
}
