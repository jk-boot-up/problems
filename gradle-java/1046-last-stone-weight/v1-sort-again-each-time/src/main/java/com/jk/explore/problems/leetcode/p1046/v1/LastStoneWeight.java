package com.jk.explore.problems.leetcode.p1046.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class LastStoneWeight {

    public int lastStoneWeight(int[] stones) {
        List<Integer> list = new ArrayList<>();
        for (int stone : stones) list.add(stone);
        while (list.size() > 1) {
            Collections.sort(list);
            int rest = list.removeLast() - list.removeLast();
            if (rest > 0) list.add(rest);
        }
        return list.isEmpty() ? 0 : list.getFirst();
    }
}
