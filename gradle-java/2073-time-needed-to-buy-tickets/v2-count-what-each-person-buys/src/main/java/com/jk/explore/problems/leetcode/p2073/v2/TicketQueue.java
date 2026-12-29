package com.jk.explore.problems.leetcode.p2073.v2;

import java.util.*;

public class TicketQueue {

    public int timeRequiredToBuy(int[] tickets, int k) {
        int time = 0;
        for (int i = 0; i < tickets.length; i++) time += Math.min(tickets[i], i <= k ? tickets[k] : tickets[k] - 1);
        return time;
    }
}
