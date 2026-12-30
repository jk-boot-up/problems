package com.jk.explore.problems.leetcode.p1626.v2;

import java.util.Arrays;

public class BestTeam {

    public int bestTeamScore(int[] scores, int[] ages) {
        int n = scores.length;
        int[] sorted = scores.clone(), tree = new int[n + 1];
        Arrays.sort(sorted);
        Integer[] order = new Integer[n];
        Arrays.setAll(order, i -> i);
        Arrays.sort(order, (a, b) -> ages[a] != ages[b] ? Integer.compare(ages[a], ages[b]) : Integer.compare(scores[a], scores[b]));
        int best = 0;
        for (int p : order) {
            int rank = Arrays.binarySearch(sorted, scores[p]), team = 0;
            while (rank + 1 < n && sorted[rank + 1] == scores[p]) rank++; // one rank for equal scores
            for (int i = rank + 1; i > 0; i &= i - 1) team = Math.max(team, tree[i]);
            team += scores[p];
            for (int i = rank + 1; i <= n; i += i & -i) tree[i] = Math.max(tree[i], team);
            best = Math.max(best, team);
        }
        return best;
    }
}
