package com.jk.explore.problems.leetcode.p0717.v1;

import java.util.*;

public class OneBitCharacter {

    public boolean isOneBitCharacter(int[] bits) {
        int i = bits.length - 2;
        while (i >= 0 && bits[i] == 1) i--;
        return (bits.length - i) % 2 == 0;
    }
}
