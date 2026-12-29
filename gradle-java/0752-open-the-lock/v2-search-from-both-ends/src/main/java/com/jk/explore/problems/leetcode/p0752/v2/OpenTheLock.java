package com.jk.explore.problems.leetcode.p0752.v2;

import java.util.*;

public class OpenTheLock {

    public int openLock(String[] deadends, String target) {
        MyHashSet<String> closed = new MyHashSet<>();
        for (String d : deadends) closed.add(d);
        if (closed.contains("0000") || closed.contains(target)) return -1;
        if (target.equals("0000")) return 0;
        MyHashSet<String> near = new MyHashSet<>(), far = new MyHashSet<>();
        near.add("0000");
        far.add(target);
        for (int turns = 1; !near.isEmpty() && !far.isEmpty(); turns++) {
            if (near.size() > far.size()) {
                MyHashSet<String> t = near;
                near = far;
                far = t;
            }
            MyHashSet<String> next = new MyHashSet<>();
            for (String lock : near) {
                closed.add(lock);
                for (int i = 0; i < 4; i++) {
                    for (int d : new int[]{1, 9}) {
                        char digit = (char) ('0' + (lock.charAt(i) - '0' + d) % 10);
                        String turned = lock.substring(0, i) + digit + lock.substring(i + 1);
                        if (far.contains(turned)) return turns;
                        if (!closed.contains(turned)) next.add(turned);
                    }
                }
            }
            near = next;
        }
        return -1;
    }
}
