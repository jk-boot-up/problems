package com.jk.explore.problems.leetcode.p0946.v2;

import java.util.*;

public class ValidateStackSequences {

    public boolean validateStackSequences(int[] pushed, int[] popped) {
        int size = 0, next = 0;
        for (int x : pushed) {
            pushed[size++] = x;
            while (size > 0 && pushed[size - 1] == popped[next]) {
                size--;
                next++;
            }
        }
        return size == 0;
    }
}
