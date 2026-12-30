package com.jk.explore.problems.leetcode.p0851.v1;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class LoudAndRich {

    public int[] loudAndRich(int[][] richer, int[] quiet) {
        int n = quiet.length;
        List<List<Integer>> below = new ArrayList<>();
        int[] waiting = new int[n], answer = new int[n];
        for (int i = 0; i < n; i++) {
            below.add(new ArrayList<>());
            answer[i] = i;
        }
        for (int[] r : richer) {
            below.get(r[0]).add(r[1]);
            waiting[r[1]]++;
        }
        Deque<Integer> ready = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (waiting[i] == 0) ready.add(i);
        while (!ready.isEmpty()) {
            int x = ready.poll();
            for (int y : below.get(x)) {
                if (quiet[answer[x]] < quiet[answer[y]]) answer[y] = answer[x];
                if (--waiting[y] == 0) ready.add(y);
            }
        }
        return answer;
    }
}
