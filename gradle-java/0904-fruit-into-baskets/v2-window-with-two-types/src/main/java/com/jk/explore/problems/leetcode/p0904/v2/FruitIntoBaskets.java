package com.jk.explore.problems.leetcode.p0904.v2;

import java.util.*;

public class FruitIntoBaskets {

    public int totalFruit(int[] fruits) {
        MyHashMap<Integer, Integer> count = new MyHashMap<>();
        int left = 0, best = 0;
        for (int right = 0; right < fruits.length; right++) {
            count.merge(fruits[right], 1, Integer::sum);
            while (count.size() > 2) {
                int f = fruits[left++];
                if (count.merge(f, -1, Integer::sum) == 0) count.remove(f);
            }
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
