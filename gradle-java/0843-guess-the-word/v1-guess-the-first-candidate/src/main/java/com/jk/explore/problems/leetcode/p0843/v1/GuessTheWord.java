package com.jk.explore.problems.leetcode.p0843.v1;

import java.util.ArrayList;
import java.util.List;

public class GuessTheWord {

    public interface Master {
        int guess(String word);
    }

    public void findSecretWord(String[] words, Master master) {
        List<String> left = new ArrayList<>(List.of(words));
        while (!left.isEmpty()) {
            String guess = left.getFirst();
            int answer = master.guess(guess);
            if (answer == 6) return;
            left.removeIf(w -> matches(w, guess) != answer);
        }
    }

    private int matches(String a, String b) {
        int m = 0;
        for (int i = 0; i < 6; i++) if (a.charAt(i) == b.charAt(i)) m++;
        return m;
    }
}
