package com.jk.explore.problems.leetcode.p0470.v1;

import java.util.Random;

public class Rand10FromRand7 {

    private final Random random = new Random();

    public int rand10() {
        int coin, five;
        do coin = rand7(); while (coin == 7);
        do five = rand7(); while (five > 5);
        return coin % 2 == 0 ? five + 5 : five;
    }

    int rand7() {
        return random.nextInt(7) + 1;
    }
}
