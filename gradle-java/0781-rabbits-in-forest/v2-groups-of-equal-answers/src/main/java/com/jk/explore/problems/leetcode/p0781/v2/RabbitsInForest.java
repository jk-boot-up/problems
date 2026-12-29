package com.jk.explore.problems.leetcode.p0781.v2;

import java.util.*;

public class RabbitsInForest {

    public int numRabbits(int[] answers) {
        MyHashMap<Integer, Integer> places = new MyHashMap<>();
        int rabbits = 0;
        for (int x : answers) {
            int free = places.getOrDefault(x, 0);
            if (free == 0) {
                rabbits += x + 1;
                places.put(x, x);
            } else places.put(x, free - 1);
        }
        return rabbits;
    }
}
