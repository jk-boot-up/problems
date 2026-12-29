package com.jk.explore.problems.leetcode.p0433.v1;

import java.util.*;

public class MinimumGeneticMutation {

    public int minMutation(String startGene, String endGene, String[] bank) {
        int steps = search(startGene, endGene, bank, new boolean[bank.length]);
        return steps > bank.length ? -1 : steps;
    }

    private int search(String gene, String goal, String[] bank, boolean[] used) {
        if (gene.equals(goal)) return 0;
        int best = bank.length + 1;
        for (int i = 0; i < bank.length; i++) {
            if (used[i] || !oneApart(gene, bank[i])) continue;
            used[i] = true;
            best = Math.min(best, 1 + search(bank[i], goal, bank, used));
            used[i] = false;
        }
        return best;
    }

    private boolean oneApart(String a, String b) {
        int different = 0;
        for (int i = 0; i < a.length(); i++) if (a.charAt(i) != b.charAt(i)) different++;
        return different == 1;
    }
}
