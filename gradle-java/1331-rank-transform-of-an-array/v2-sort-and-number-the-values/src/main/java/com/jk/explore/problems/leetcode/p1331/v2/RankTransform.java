package com.jk.explore.problems.leetcode.p1331.v2;

import java.util.Arrays;

public class RankTransform {

    public int[] arrayRankTransform(int[] arr) {
        int[] sorted = arr.clone();
        Arrays.sort(sorted);
        MyHashMap<Integer, Integer> rank = new MyHashMap<>();
        for (int x : sorted) if (!rank.containsKey(x)) rank.put(x, rank.size() + 1);
        int[] out = new int[arr.length];
        for (int i = 0; i < arr.length; i++) out[i] = rank.get(arr[i]);
        return out;
    }
}
