package com.jk.explore.problems.leetcode.p3019.v1;

import java.util.*;

public class ChangingKeys {

    public int countKeyChanges(String s) {
        String keys = s.toLowerCase();
        int changes = 0;
        for (int i = 1; i < keys.length(); i++) if (keys.charAt(i) != keys.charAt(i - 1)) changes++;
        return changes;
    }
}
