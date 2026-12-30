package com.jk.explore.problems.leetcode.p2251.v2;

import java.util.Map;
import java.util.TreeMap;

public class FlowersInFullBloom {

    public int[] fullBloomFlowers(int[][] flowers, int[] people) {
        TreeMap<Integer, Integer> open = new TreeMap<>(Map.of(0, 0));
        for (int[] f : flowers) {
            open.merge(f[0], 1, Integer::sum);
            open.merge(f[1] + 1, -1, Integer::sum);
        }
        int sum = 0;
        for (Map.Entry<Integer, Integer> e : open.entrySet()) e.setValue(sum += e.getValue());
        int[] answer = new int[people.length];
        for (int j = 0; j < people.length; j++) answer[j] = open.floorEntry(people[j]).getValue();
        return answer;
    }
}
