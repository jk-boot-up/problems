package com.jk.explore.problems.leetcode.p0390.v1;

import java.util.*;

public class EliminationGame {

    public int lastRemaining(int n) {
        int[] list = new int[n];
        for (int i = 0; i < n; i++) list[i] = i + 1;
        int count = n;
        while (count > 1) {
            count /= 2;
            int[] next = new int[count]; // written in reverse, so the next round starts on the left again
            for (int i = 0; i < count; i++) next[count - 1 - i] = list[2 * i + 1];
            list = next;
        }
        return list[0];
    }
}
