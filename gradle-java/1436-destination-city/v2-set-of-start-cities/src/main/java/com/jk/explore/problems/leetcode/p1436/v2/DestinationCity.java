package com.jk.explore.problems.leetcode.p1436.v2;

import java.util.List;

public class DestinationCity {

    public String destCity(List<List<String>> paths) {
        MyHashSet<String> starts = new MyHashSet<>();
        for (List<String> path : paths) starts.add(path.get(0));
        for (List<String> path : paths) if (!starts.contains(path.get(1))) return path.get(1);
        return "";
    }
}
