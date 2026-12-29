package com.jk.explore.problems.leetcode.p1488.v1;

import java.util.*;

public class AvoidFlood {

    public int[] avoidFlood(int[] rains) {
        int[] out = new int[rains.length];
        MyHashMap<Integer, Integer> lastRain = new MyHashMap<>();
        for (int day = 0; day < rains.length; day++) {
            int lake = rains[day];
            if (lake == 0) continue;
            out[day] = -1;
            Integer last = lastRain.put(lake, day);
            if (last == null) continue;
            int dry = last;
            while (dry < day && out[dry] != 0) dry++;
            if (dry == day) return new int[0];
            out[dry] = lake;
        }
        for (int i = 0; i < out.length; i++) if (out[i] == 0) out[i] = 1;
        return out;
    }
}
