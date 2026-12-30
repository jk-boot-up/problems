package com.jk.explore.problems.leetcode.p1636.v2;

import java.util.ArrayList;
import java.util.List;

public class FrequencySort {

    public int[] frequencySort(int[] nums) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        List<Integer> list = new ArrayList<>();
        for (int x : nums) {
            count.merge(x, 1, Integer::sum);
            list.add(x);
        }
        list.sort((a, b) -> {
            int byCount = count.get(a) - count.get(b);
            return byCount != 0 ? byCount : b - a;
        });
        return list.stream().mapToInt(Integer::intValue).toArray();
    }
}
