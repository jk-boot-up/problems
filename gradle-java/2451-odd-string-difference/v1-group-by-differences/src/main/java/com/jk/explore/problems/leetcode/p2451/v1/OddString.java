package com.jk.explore.problems.leetcode.p2451.v1;

import java.util.*;

public class OddString {

    public String oddString(String[] words) {
        MyHashMap<String, int[]> groups = new MyHashMap<>(); // differences -> count, last index
        for (int i = 0; i < words.length; i++) {
            StringBuilder key = new StringBuilder();
            for (int j = 1; j < words[i].length(); j++) key.append(words[i].charAt(j) - words[i].charAt(j - 1)).append(',');
            int[] group = groups.computeIfAbsent(key.toString(), k -> new int[2]);
            group[0]++;
            group[1] = i;
        }
        for (int[] group : groups.values()) if (group[0] == 1) return words[group[1]];
        throw new IllegalArgumentException("no odd word");
    }
}
