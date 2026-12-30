package com.jk.explore.problems.leetcode.p0851.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class LoudAndRich {

    private List<List<Integer>> above;
    private int[] quiet, answer;

    public int[] loudAndRich(int[][] richer, int[] quiet) {
        int n = quiet.length;
        this.quiet = quiet;
        above = new ArrayList<>();
        for (int i = 0; i < n; i++) above.add(new ArrayList<>());
        for (int[] r : richer) above.get(r[1]).add(r[0]);
        answer = new int[n];
        Arrays.fill(answer, -1);
        for (int i = 0; i < n; i++) find(i);
        return answer;
    }

    private int find(int x) {
        if (answer[x] >= 0) return answer[x];
        answer[x] = x;
        for (int y : above.get(x)) if (quiet[find(y)] < quiet[answer[x]]) answer[x] = answer[y];
        return answer[x];
    }
}
