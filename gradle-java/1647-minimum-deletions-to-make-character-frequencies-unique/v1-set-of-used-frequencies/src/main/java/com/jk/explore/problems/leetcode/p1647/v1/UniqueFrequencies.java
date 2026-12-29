package com.jk.explore.problems.leetcode.p1647.v1;

import java.util.*;

public class UniqueFrequencies {

    public int minDeletions(String s) {
        int[] count = new int[26];
        for (char c : s.toCharArray()) count[c - 'a']++;
        MyHashSet<Integer> used = new MyHashSet<>();
        int deletions = 0;
        for (int f : count) {
            for (; f > 0 && used.contains(f); f--) deletions++;
            if (f > 0) used.add(f);
        }
        return deletions;
    }
}
