package com.jk.explore.problems.leetcode.p3161.v1;

import java.util.ArrayList;
import java.util.List;
import java.util.TreeSet;

public class BlockPlacementQueries {

    public List<Boolean> getResults(int[][] queries) {
        TreeSet<Integer> obstacles = new TreeSet<>();
        List<Boolean> answers = new ArrayList<>();
        for (int[] q : queries) {
            if (q[0] == 1) {
                obstacles.add(q[1]);
                continue;
            }
            int last = 0;
            boolean fits = false;
            for (int o : obstacles.headSet(q[1], true)) {
                fits |= o - last >= q[2];
                last = o;
            }
            answers.add(fits || q[1] - last >= q[2]);
        }
        return answers;
    }
}
