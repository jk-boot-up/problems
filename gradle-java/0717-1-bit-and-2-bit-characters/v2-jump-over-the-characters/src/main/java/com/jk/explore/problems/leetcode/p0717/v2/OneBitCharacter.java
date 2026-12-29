package com.jk.explore.problems.leetcode.p0717.v2;

import java.util.*;

public class OneBitCharacter {

    public boolean isOneBitCharacter(int[] bits) {
        int i = 0;
        while (i < bits.length - 1) i += bits[i] + 1;
        return i == bits.length - 1;
    }
}
