package com.jk.explore.problems.leetcode.p1604.v2;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.TreeMap;

public class KeyCardAlert {

    public List<String> alertNames(String[] keyName, String[] keyTime) {
        TreeMap<String, List<Integer>> uses = new TreeMap<>();
        for (int i = 0; i < keyName.length; i++) {
            String t = keyTime[i];
            int minute = 60 * Integer.parseInt(t.substring(0, 2)) + Integer.parseInt(t.substring(3));
            uses.computeIfAbsent(keyName[i], k -> new ArrayList<>()).add(minute);
        }
        List<String> out = new ArrayList<>();
        uses.forEach((name, times) -> {
            Collections.sort(times);
            for (int i = 2; i < times.size(); i++) {
                if (times.get(i) - times.get(i - 2) > 60) continue;
                out.add(name);
                break;
            }
        });
        return out;
    }
}
