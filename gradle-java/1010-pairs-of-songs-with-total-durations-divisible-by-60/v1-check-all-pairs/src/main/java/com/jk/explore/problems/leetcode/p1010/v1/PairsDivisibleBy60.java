package com.jk.explore.problems.leetcode.p1010.v1;

import java.util.*;

public class PairsDivisibleBy60 {

    public int numPairsDivisibleBy60(int[] time) {
        int pairs = 0;
        for (int i = 0; i < time.length; i++)
            for (int j = i + 1; j < time.length; j++) if ((time[i] + time[j]) % 60 == 0) pairs++;
        return pairs;
    }
}
