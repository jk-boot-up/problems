package com.jk.explore.problems.leetcode.p3170.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class ClearStars {

    public String clearStars(String s) {
        List<Deque<Integer>> places = new ArrayList<>();
        for (int i = 0; i < 26; i++) places.add(new ArrayDeque<>());
        char[] a = s.toCharArray();
        for (int i = 0; i < a.length; i++) {
            if (a[i] != '*') {
                places.get(a[i] - 'a').push(i);
                continue;
            }
            int smallest = 0;
            while (places.get(smallest).isEmpty()) smallest++;
            a[places.get(smallest).pop()] = '*';
        }
        return new String(a).replace("*", "");
    }
}
