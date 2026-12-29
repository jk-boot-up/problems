package com.jk.explore.problems.leetcode.p2300.v1;

import java.util.*;

public class SuccessfulPairs {

    public int[] successfulPairs(int[] spells, int[] potions, long success) {
        int[] pairs = new int[spells.length];
        for (int i = 0; i < spells.length; i++)
            for (int potion : potions) if ((long) spells[i] * potion >= success) pairs[i]++;
        return pairs;
    }
}
