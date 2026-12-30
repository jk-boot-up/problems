package com.jk.explore.problems.leetcode.p2197.v1;

import java.util.ArrayList;
import java.util.List;

public class ReplaceNonCoprimes {

    public List<Integer> replaceNonCoprimes(int[] nums) {
        List<Integer> list = new ArrayList<>();
        for (int x : nums) list.add(x);
        for (int i = 0; i + 1 < list.size(); i++) {
            int gcd = gcd(list.get(i), list.get(i + 1));
            if (gcd == 1) continue;
            list.set(i, list.get(i) / gcd * list.remove(i + 1));
            i = -1;
        }
        return list;
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }
}
