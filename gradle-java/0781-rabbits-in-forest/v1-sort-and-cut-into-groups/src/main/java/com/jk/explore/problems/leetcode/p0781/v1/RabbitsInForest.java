package com.jk.explore.problems.leetcode.p0781.v1;

import java.util.Arrays;

public class RabbitsInForest {

    public int numRabbits(int[] answers) {
        Arrays.sort(answers);
        int rabbits = 0;
        for (int i = 0; i < answers.length; ) {
            int x = answers[i], end = i + x + 1;
            rabbits += x + 1;
            while (i < answers.length && i < end && answers[i] == x) i++;
        }
        return rabbits;
    }
}
