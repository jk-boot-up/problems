package com.jk.explore.problems.leetcode.p1488.v2;

import java.util.TreeSet;

public class AvoidFlood {

    public int[] avoidFlood(int[] rains) {
        int[] out = new int[rains.length];
        MyHashMap<Integer, Integer> lastRain = new MyHashMap<>();
        TreeSet<Integer> dryDays = new TreeSet<>();
        for (int day = 0; day < rains.length; day++) {
            int lake = rains[day];
            if (lake == 0) {
                dryDays.add(day);
                out[day] = 1;
                continue;
            }
            out[day] = -1;
            Integer last = lastRain.get(lake);
            if (last != null) {
                Integer dry = dryDays.higher(last);
                if (dry == null) return new int[0];
                out[dry] = lake;
                dryDays.remove(dry);
            }
            lastRain.put(lake, day);
        }
        return out;
    }
}
