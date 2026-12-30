package com.jk.explore.problems.leetcode.p2073.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class TicketQueue {

    public int timeRequiredToBuy(int[] tickets, int k) {
        int[] left = tickets.clone();
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < left.length; i++) queue.add(i);
        for (int time = 1; ; time++) {
            int i = queue.poll();
            if (--left[i] > 0) queue.add(i);
            else if (i == k) return time;
        }
    }
}
