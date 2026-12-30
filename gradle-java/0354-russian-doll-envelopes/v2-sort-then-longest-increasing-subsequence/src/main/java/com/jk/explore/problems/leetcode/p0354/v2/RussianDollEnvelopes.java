package com.jk.explore.problems.leetcode.p0354.v2;

import java.util.Arrays;

public class RussianDollEnvelopes {

    public int maxEnvelopes(int[][] envelopes) {
        int[][] e = envelopes.clone();
        Arrays.sort(e, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int[] tails = new int[e.length];
        int size = 0;
        for (int[] x : e) {
            int at = Arrays.binarySearch(tails, 0, size, x[1]);
            if (at < 0) at = -at - 1;
            tails[at] = x[1];
            if (at == size) size++;
        }
        return size;
    }
}
