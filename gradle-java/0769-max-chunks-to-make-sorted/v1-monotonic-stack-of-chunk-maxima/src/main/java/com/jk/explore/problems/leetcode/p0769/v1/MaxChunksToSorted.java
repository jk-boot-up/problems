package com.jk.explore.problems.leetcode.p0769.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class MaxChunksToSorted {

    public int maxChunksToSorted(int[] arr) {
        Deque<Integer> maxima = new ArrayDeque<>();
        for (int x : arr) {
            int max = x;
            while (!maxima.isEmpty() && maxima.peek() > x) max = Math.max(max, maxima.pop());
            maxima.push(max);
        }
        return maxima.size();
    }
}
