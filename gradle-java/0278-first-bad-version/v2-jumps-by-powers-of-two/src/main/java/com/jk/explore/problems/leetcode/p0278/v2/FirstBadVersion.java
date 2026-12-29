package com.jk.explore.problems.leetcode.p0278.v2;

import java.util.*;

public class FirstBadVersion {

    private final java.util.function.IntPredicate isBadVersion;

    public FirstBadVersion(java.util.function.IntPredicate isBadVersion) {
        this.isBadVersion = isBadVersion;
    }

    public int firstBadVersion(int n) {
        int good = 0;
        for (int jump = 1 << 30; jump > 0; jump /= 2)
            if (jump <= n - good && !isBadVersion.test(good + jump)) good += jump;
        return good + 1;
    }
}
