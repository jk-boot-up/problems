package com.jk.explore.problems.leetcode.p1760.v1;

import java.util.PriorityQueue;

public class MinimumBagLimit {

    public int minimumSize(int[] nums, int maxOperations) {
        PriorityQueue<int[]> bags = new PriorityQueue<>((a, b) -> Integer.compare(largest(b), largest(a)));
        for (int x : nums) bags.add(new int[]{x, 1});
        for (int k = 0; k < maxOperations; k++) {
            int[] bag = bags.poll();
            bag[1]++;
            bags.add(bag);
        }
        return largest(bags.peek());
    }

    private int largest(int[] bag) {
        return (bag[0] - 1) / bag[1] + 1;
    }
}
