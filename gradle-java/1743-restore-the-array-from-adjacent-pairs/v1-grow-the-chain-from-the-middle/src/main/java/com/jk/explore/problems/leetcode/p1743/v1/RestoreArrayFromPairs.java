package com.jk.explore.problems.leetcode.p1743.v1;

import java.util.ArrayDeque;
import java.util.Deque;

public class RestoreArrayFromPairs {

    public int[] restoreArray(int[][] adjacentPairs) {
        Deque<Integer> chain = new ArrayDeque<>();
        boolean[] used = new boolean[adjacentPairs.length];
        chain.add(adjacentPairs[0][0]);
        chain.add(adjacentPairs[0][1]);
        used[0] = true;
        while (chain.size() <= adjacentPairs.length) {
            for (int i = 1; i < adjacentPairs.length; i++) {
                if (used[i]) continue;
                int a = adjacentPairs[i][0], b = adjacentPairs[i][1];
                used[i] = true;
                if (chain.getFirst() == a) chain.addFirst(b);
                else if (chain.getFirst() == b) chain.addFirst(a);
                else if (chain.getLast() == a) chain.addLast(b);
                else if (chain.getLast() == b) chain.addLast(a);
                else used[i] = false;
            }
        }
        return chain.stream().mapToInt(Integer::intValue).toArray();
    }
}
