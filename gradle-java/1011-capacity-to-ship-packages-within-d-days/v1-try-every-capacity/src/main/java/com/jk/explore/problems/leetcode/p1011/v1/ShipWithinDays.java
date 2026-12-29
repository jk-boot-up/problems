package com.jk.explore.problems.leetcode.p1011.v1;

import java.util.*;

public class ShipWithinDays {

    public int shipWithinDays(int[] weights, int days) {
        int capacity = 0;
        for (int w : weights) capacity = Math.max(capacity, w);
        while (true) {
            int used = 1, load = 0;
            for (int w : weights) {
                if (load + w > capacity) {
                    used++;
                    load = 0;
                }
                load += w;
            }
            if (used <= days) return capacity;
            capacity++;
        }
    }
}
