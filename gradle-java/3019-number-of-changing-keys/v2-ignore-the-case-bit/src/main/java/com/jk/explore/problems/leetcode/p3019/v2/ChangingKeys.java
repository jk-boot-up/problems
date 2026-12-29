package com.jk.explore.problems.leetcode.p3019.v2;

import java.util.*;

public class ChangingKeys {

    public int countKeyChanges(String s) {
        int changes = 0;
        for (int i = 1; i < s.length(); i++) if (((s.charAt(i) ^ s.charAt(i - 1)) & 31) != 0) changes++;
        return changes;
    }
}
