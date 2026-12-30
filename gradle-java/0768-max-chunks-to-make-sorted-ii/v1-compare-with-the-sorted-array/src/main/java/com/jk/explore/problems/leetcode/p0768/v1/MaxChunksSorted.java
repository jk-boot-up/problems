package com.jk.explore.problems.leetcode.p0768.v1;

import java.util.Arrays;

public class MaxChunksSorted {

    public int maxChunksToSorted(int[] arr) {
        int[] sorted = arr.clone();
        Arrays.sort(sorted);
        int chunks = 0;
        long difference = 0;
        for (int i = 0; i < arr.length; i++) {
            difference += arr[i] - sorted[i];
            if (difference == 0) chunks++;
        }
        return chunks;
    }
}
