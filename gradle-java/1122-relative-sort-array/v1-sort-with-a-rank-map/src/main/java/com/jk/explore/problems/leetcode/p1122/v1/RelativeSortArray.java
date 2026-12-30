package com.jk.explore.problems.leetcode.p1122.v1;

import java.util.ArrayList;
import java.util.List;

public class RelativeSortArray {

    public int[] relativeSortArray(int[] arr1, int[] arr2) {
        MyHashMap<Integer, Integer> rank = new MyHashMap<>();
        for (int i = 0; i < arr2.length; i++) rank.put(arr2[i], i);
        List<Integer> list = new ArrayList<>();
        for (int x : arr1) list.add(x);
        list.sort((a, b) -> {
            int p = rank.getOrDefault(a, arr2.length), q = rank.getOrDefault(b, arr2.length);
            return p != q ? p - q : a - b;
        });
        int[] out = new int[arr1.length];
        for (int i = 0; i < out.length; i++) out[i] = list.get(i);
        return out;
    }
}
