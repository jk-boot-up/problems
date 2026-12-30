package com.jk.explore.problems.leetcode.p0898.v2;

import java.util.ArrayList;
import java.util.List;

public class SubarrayBitwiseOrs {

    public int subarrayBitwiseORs(int[] arr) {
        MyHashSet<Integer> all = new MyHashSet<>();
        List<Integer> ending = List.of();
        for (int x : arr) {
            List<Integer> next = new ArrayList<>(List.of(x));
            for (int y : ending) if ((y | x) != next.getLast()) next.add(y | x);
            for (int y : next) all.add(y);
            ending = next;
        }
        return all.size();
    }
}
