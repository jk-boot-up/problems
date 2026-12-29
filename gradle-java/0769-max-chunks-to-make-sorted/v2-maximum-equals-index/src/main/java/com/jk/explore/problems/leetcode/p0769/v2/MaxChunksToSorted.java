package com.jk.explore.problems.leetcode.p0769.v2;

import java.util.*;

public class MaxChunksToSorted {

    public int maxChunksToSorted(int[] arr) {
        int max = 0, chunks = 0;
        for (int i = 0; i < arr.length; i++) {
            max = Math.max(max, arr[i]);
            if (max == i) chunks++;
        }
        return chunks;
    }
}
