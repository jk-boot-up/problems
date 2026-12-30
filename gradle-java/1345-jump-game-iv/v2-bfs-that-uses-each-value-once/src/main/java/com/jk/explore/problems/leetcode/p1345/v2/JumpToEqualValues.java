package com.jk.explore.problems.leetcode.p1345.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class JumpToEqualValues {

    public int minJumps(int[] arr) {
        int n = arr.length;
        MyHashMap<Integer, List<Integer>> places = new MyHashMap<>();
        for (int i = 0; i < n; i++) places.computeIfAbsent(arr[i], k -> new ArrayList<>()).add(i);
        boolean[] seen = new boolean[n];
        seen[0] = true;
        Deque<Integer> queue = new ArrayDeque<>(List.of(0));
        for (int steps = 0; ; steps++) {
            for (int left = queue.size(); left > 0; left--) {
                int i = queue.poll();
                if (i == n - 1) return steps;
                List<Integer> next = places.getOrDefault(arr[i], new ArrayList<>());
                places.remove(arr[i]);
                next.add(i + 1);
                if (i > 0) next.add(i - 1);
                for (int j : next) {
                    if (seen[j]) continue;
                    seen[j] = true;
                    queue.add(j);
                }
            }
        }
    }
}
