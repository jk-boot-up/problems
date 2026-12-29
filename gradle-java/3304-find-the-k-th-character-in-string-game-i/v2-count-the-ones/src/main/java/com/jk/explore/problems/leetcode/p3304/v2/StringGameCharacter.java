package com.jk.explore.problems.leetcode.p3304.v2;

import java.util.*;

public class StringGameCharacter {

    public char kthCharacter(int k) {
        return (char) ('a' + Integer.bitCount(k - 1) % 26);
    }
}
