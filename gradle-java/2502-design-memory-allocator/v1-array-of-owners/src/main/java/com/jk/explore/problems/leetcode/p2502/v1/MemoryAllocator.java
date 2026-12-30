package com.jk.explore.problems.leetcode.p2502.v1;

import java.util.Arrays;

public class MemoryAllocator {

    private final int[] owner;

    public MemoryAllocator(int n) {
        owner = new int[n];
    }

    public int allocate(int size, int mID) {
        for (int i = 0, run = 0; i < owner.length; i++) {
            run = owner[i] == 0 ? run + 1 : 0;
            if (run == size) {
                Arrays.fill(owner, i - size + 1, i + 1, mID);
                return i - size + 1;
            }
        }
        return -1;
    }

    public int freeMemory(int mID) {
        int freed = 0;
        for (int i = 0; i < owner.length; i++) {
            if (owner[i] == mID) {
                owner[i] = 0;
                freed++;
            }
        }
        return freed;
    }
}
