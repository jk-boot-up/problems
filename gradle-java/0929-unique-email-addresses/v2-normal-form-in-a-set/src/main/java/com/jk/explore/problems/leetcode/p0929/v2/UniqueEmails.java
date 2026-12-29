package com.jk.explore.problems.leetcode.p0929.v2;

import java.util.*;

public class UniqueEmails {

    public int numUniqueEmails(String[] emails) {
        MyHashSet<String> seen = new MyHashSet<>();
        for (String e : emails) {
            int at = e.indexOf('@'), plus = e.indexOf('+');
            String local = e.substring(0, plus < 0 || plus > at ? at : plus).replace(".", "");
            seen.add(local + e.substring(at));
        }
        return seen.size();
    }
}
