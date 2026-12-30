package com.jk.explore.problems.leetcode.p3161.v2;

import java.util.ArrayList;
import java.util.List;
import java.util.TreeSet;

public class BlockPlacementQueries {

    private int size = 1;
    private int[] tree;

    public List<Boolean> getResults(int[][] queries) {
        int max = 0;
        for (int[] q : queries) max = Math.max(max, q[1]);
        size = 1;
        while (size <= max) size *= 2;
        tree = new int[2 * size];
        TreeSet<Integer> obstacles = new TreeSet<>(List.of(0));
        List<Boolean> answers = new ArrayList<>();
        for (int[] q : queries) {
            int x = q[1];
            if (q[0] == 1) {
                Integer next = obstacles.higher(x);
                set(x, x - obstacles.lower(x));
                if (next != null) set(next, next - x);
                obstacles.add(x);
            } else {
                int last = obstacles.floor(x);
                answers.add(Math.max(x - last, maxUpTo(last)) >= q[2]);
            }
        }
        return answers;
    }

    private void set(int i, int gap) {
        for (tree[i += size] = gap; i > 1; i /= 2) tree[i / 2] = Math.max(tree[i], tree[i ^ 1]);
    }

    private int maxUpTo(int r) {
        int best = 0;
        for (int l = size, h = r + size + 1; l < h; l /= 2, h /= 2) {
            if (l % 2 == 1) best = Math.max(best, tree[l++]);
            if (h % 2 == 1) best = Math.max(best, tree[--h]);
        }
        return best;
    }
}
