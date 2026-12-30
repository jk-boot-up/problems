package com.jk.explore.problems.leetcode.p0767.v1;

import java.util.PriorityQueue;

public class ReorganizeString {

    public String reorganizeString(String s) {
        int[] count = new int[26];
        for (char c : s.toCharArray()) count[c - 'a']++;
        PriorityQueue<Integer> heap = new PriorityQueue<>((a, b) -> Integer.compare(count[b], count[a]));
        for (int c = 0; c < 26; c++) if (count[c] > 0) heap.add(c);
        StringBuilder out = new StringBuilder();
        int waiting = -1;
        while (!heap.isEmpty()) {
            int c = heap.poll();
            out.append((char) ('a' + c));
            count[c]--;
            if (waiting >= 0) heap.add(waiting);
            waiting = count[c] > 0 ? c : -1;
        }
        return waiting >= 0 ? "" : out.toString();
    }
}
