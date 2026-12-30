package com.jk.explore.problems.leetcode.p0632.v2;

import java.util.Comparator;
import java.util.List;
import java.util.PriorityQueue;

public class SmallestRangeKLists {

    public int[] smallestRange(List<List<Integer>> nums) {
        PriorityQueue<int[]> heap = new PriorityQueue<>(Comparator.comparingInt(a -> a[0])); // value, list, index
        int max = Integer.MIN_VALUE;
        for (int i = 0; i < nums.size(); i++) {
            int x = nums.get(i).getFirst();
            heap.add(new int[]{x, i, 0});
            max = Math.max(max, x);
        }
        int[] best = {heap.peek()[0], max};
        while (true) {
            int[] min = heap.poll();
            if (max - min[0] < best[1] - best[0]) best = new int[]{min[0], max};
            List<Integer> list = nums.get(min[1]);
            if (min[2] + 1 == list.size()) return best;
            int x = list.get(min[2] + 1);
            max = Math.max(max, x);
            heap.add(new int[]{x, min[1], min[2] + 1});
        }
    }
}
