package com.jk.explore.problems.leetcode.p2241.v2;

import java.util.*;

public class ATM {

    private static final int[] VALUE = {20, 50, 100, 200, 500};
    private final long[] stock = new long[5];

    public void deposit(int[] banknotesCount) {
        for (int i = 0; i < 5; i++) stock[i] += banknotesCount[i];
    }

    public int[] withdraw(int amount) {
        int[] notes = new int[5];
        for (int i = 4; i >= 0; i--) {
            notes[i] = (int) Math.min(stock[i], amount / VALUE[i]);
            amount -= notes[i] * VALUE[i];
        }
        if (amount > 0) return new int[]{-1};
        for (int i = 0; i < 5; i++) stock[i] -= notes[i];
        return notes;
    }
}
