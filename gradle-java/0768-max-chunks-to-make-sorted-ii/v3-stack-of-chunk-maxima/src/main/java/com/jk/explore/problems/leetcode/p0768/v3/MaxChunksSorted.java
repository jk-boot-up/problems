package com.jk.explore.problems.leetcode.p0768.v3;

import java.util.ArrayDeque;
import java.util.Deque;

public class MaxChunksSorted {

    public int maxChunksToSorted(int[] arr) {
        Deque<Integer> maxima = new ArrayDeque<>();
        for (int x : arr) {
            int max = maxima.isEmpty() ? x : Math.max(x, maxima.peek());
            while (!maxima.isEmpty() && maxima.peek() > x) maxima.pop();
            maxima.push(max);
        }
        return maxima.size();
    }
}
