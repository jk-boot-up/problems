package com.jk.explore.problems.leetcode.p0815.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class BusRoutes {

    public int numBusesToDestination(int[][] routes, int source, int target) {
        if (source == target) return 0;
        MyHashMap<Integer, List<Integer>> busesAt = new MyHashMap<>();
        for (int b = 0; b < routes.length; b++)
            for (int stop : routes[b]) busesAt.computeIfAbsent(stop, s -> new ArrayList<>()).add(b);
        boolean[] used = new boolean[routes.length];
        MyHashSet<Integer> seen = new MyHashSet<>();
        Deque<Integer> queue = new ArrayDeque<>(List.of(source));
        seen.add(source);
        for (int buses = 1; !queue.isEmpty(); buses++) {
            for (int k = queue.size(); k > 0; k--) {
                for (int b : busesAt.getOrDefault(queue.poll(), List.of())) {
                    if (used[b]) continue;
                    used[b] = true;
                    for (int stop : routes[b]) {
                        if (stop == target) return buses;
                        if (seen.add(stop)) queue.add(stop);
                    }
                }
            }
        }
        return -1;
    }
}
