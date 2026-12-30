package com.jk.explore.problems.leetcode.p0843.v2;

import java.util.ArrayList;
import java.util.List;

public class GuessTheWord {

    /** Given by LeetCode; here an interface so that tests can supply it. */
    public interface Master {
        int guess(String word);
    }

    public void findSecretWord(String[] words, Master master) {
        List<String> left = new ArrayList<>(List.of(words));
        while (!left.isEmpty()) {
            String guess = best(left);
            int answer = master.guess(guess);
            if (answer == 6) return;
            left.removeIf(w -> matches(w, guess) != answer);
        }
    }

    private String best(List<String> left) {
        String best = null;
        int smallest = Integer.MAX_VALUE;
        for (String g : left) {
            int[] group = new int[7];
            int worst = 0;
            for (String w : left) worst = Math.max(worst, ++group[matches(g, w)]);
            if (worst < smallest) {
                smallest = worst;
                best = g;
            }
        }
        return best;
    }

    private int matches(String a, String b) {
        int m = 0;
        for (int i = 0; i < 6; i++) if (a.charAt(i) == b.charAt(i)) m++;
        return m;
    }
}
