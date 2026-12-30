package com.jk.explore.problems.leetcode.p0846.v1;

import java.util.PriorityQueue;

public class HandOfStraights {

    public boolean isNStraightHand(int[] hand, int groupSize) {
        if (hand.length % groupSize != 0) return false;
        PriorityQueue<Integer> cards = new PriorityQueue<>();
        for (int card : hand) cards.add(card);
        while (!cards.isEmpty()) {
            int first = cards.poll();
            for (int i = 1; i < groupSize; i++) if (!cards.remove(first + i)) return false;
        }
        return true;
    }
}
