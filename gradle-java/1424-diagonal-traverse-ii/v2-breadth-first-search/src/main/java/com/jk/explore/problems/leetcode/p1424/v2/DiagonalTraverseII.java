package com.jk.explore.problems.leetcode.p1424.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class DiagonalTraverseII {

    public int[] findDiagonalOrder(List<List<Integer>> nums) {
        List<Integer> out = new ArrayList<>();
        Deque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0});
        while (!queue.isEmpty()) {
            int[] cell = queue.poll();
            int r = cell[0], c = cell[1];
            out.add(nums.get(r).get(c));
            if (c == 0 && r + 1 < nums.size()) queue.add(new int[]{r + 1, 0});
            if (c + 1 < nums.get(r).size()) queue.add(new int[]{r, c + 1});
        }
        return out.stream().mapToInt(x -> x).toArray();
    }
}
