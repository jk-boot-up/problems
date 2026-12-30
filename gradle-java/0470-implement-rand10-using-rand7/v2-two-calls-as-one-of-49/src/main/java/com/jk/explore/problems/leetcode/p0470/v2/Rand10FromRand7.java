package com.jk.explore.problems.leetcode.p0470.v2;

import java.util.Random;

public class Rand10FromRand7 {

    private final Random random = new Random();

    public int rand10() {
        int x;
        do x = 7 * (rand7() - 1) + rand7(); while (x > 40);
        return x % 10 + 1;
    }

    int rand7() {
        return random.nextInt(7) + 1;
    }
}
