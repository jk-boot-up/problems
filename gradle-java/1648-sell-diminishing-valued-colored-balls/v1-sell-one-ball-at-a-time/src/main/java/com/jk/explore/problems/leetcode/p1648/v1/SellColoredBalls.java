package com.jk.explore.problems.leetcode.p1648.v1;

import java.util.Comparator;
import java.util.PriorityQueue;

public class SellColoredBalls {

    public int maxProfit(int[] inventory, int orders) {
        PriorityQueue<Integer> piles = new PriorityQueue<>(Comparator.reverseOrder());
        for (int x : inventory) piles.add(x);
        long total = 0;
        for (; orders > 0; orders--) {
            int x = piles.poll();
            total += x;
            if (x > 1) piles.add(x - 1);
        }
        return (int) (total % 1_000_000_007);
    }
}
