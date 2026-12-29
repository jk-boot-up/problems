package com.jk.explore.problems.leetcode.p2251.v1;

import java.util.*;

public class FlowersInFullBloom {

    public int[] fullBloomFlowers(int[][] flowers, int[] people) {
        int[] answer = new int[people.length];
        for (int j = 0; j < people.length; j++)
            for (int[] f : flowers) if (f[0] <= people[j] && people[j] <= f[1]) answer[j]++;
        return answer;
    }
}
