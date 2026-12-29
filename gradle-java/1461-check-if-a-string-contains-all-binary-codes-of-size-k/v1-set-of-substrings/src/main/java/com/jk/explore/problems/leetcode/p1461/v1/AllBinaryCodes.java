package com.jk.explore.problems.leetcode.p1461.v1;

import java.util.*;

public class AllBinaryCodes {

    public boolean hasAllCodes(String s, int k) {
        MyHashSet<String> codes = new MyHashSet<>();
        for (int i = 0; i + k <= s.length(); i++) codes.add(s.substring(i, i + k));
        return codes.size() == 1 << k;
    }
}
