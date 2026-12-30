package com.jk.explore.problems.leetcode.p2866.v2;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class BeautifulTowers {

    public long maximumSumOfHeights(List<Integer> maxHeights) {
        int n = maxHeights.size();
        long[] left = slopes(maxHeights), right = slopes(maxHeights.reversed());
        long best = 0;
        for (int i = 0; i < n; i++) best = Math.max(best, left[i] + right[n - 1 - i] - maxHeights.get(i));
        return best;
    }

    private long[] slopes(List<Integer> list) {
        int n = list.size();
        int[] h = list.stream().mapToInt(Integer::intValue).toArray();
        long[] sum = new long[n];
        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!stack.isEmpty() && h[stack.peek()] >= h[i]) stack.pop();
            int lower = stack.isEmpty() ? -1 : stack.peek();
            sum[i] = (long) (i - lower) * h[i] + (lower < 0 ? 0 : sum[lower]);
            stack.push(i);
        }
        return sum;
    }
}
