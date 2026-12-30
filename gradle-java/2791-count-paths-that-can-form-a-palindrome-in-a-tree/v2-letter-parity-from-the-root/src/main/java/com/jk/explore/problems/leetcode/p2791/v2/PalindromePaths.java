package com.jk.explore.problems.leetcode.p2791.v2;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class PalindromePaths {

    private int[] mask;

    public long countPalindromePaths(List<Integer> parent, String s) {
        mask = new int[parent.size()];
        Arrays.fill(mask, -1);
        mask[0] = 0;
        MyHashMap<Integer, Integer> seen = new MyHashMap<>();
        long pairs = 0;
        for (int i = 0; i < mask.length; i++) {
            int m = maskOf(i, parent, s);
            pairs += seen.getOrDefault(m, 0);
            for (int bit = 0; bit < 26; bit++) pairs += seen.getOrDefault(m ^ 1 << bit, 0);
            seen.merge(m, 1, Integer::sum);
        }
        return pairs;
    }

    private int maskOf(int node, List<Integer> parent, String s) {
        Deque<Integer> path = new ArrayDeque<>();
        for (; mask[node] < 0; node = parent.get(node)) path.push(node);
        int m = mask[node];
        while (!path.isEmpty()) {
            int next = path.pop();
            m ^= 1 << s.charAt(next) - 'a';
            mask[next] = m;
            node = next;
        }
        return mask[node];
    }
}
