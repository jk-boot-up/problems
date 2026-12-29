package com.jk.explore.problems.leetcode.p0768.v2;

import java.util.*;

public class MaxChunksSorted {

    public int maxChunksToSorted(int[] arr) {
        int n = arr.length, chunks = 1;
        int[] min = arr.clone();
        for (int i = n - 2; i >= 0; i--) min[i] = Math.min(min[i], min[i + 1]);
        for (int i = 0, max = 0; i < n - 1; i++) {
            max = Math.max(max, arr[i]);
            if (max <= min[i + 1]) chunks++;
        }
        return chunks;
    }
}
