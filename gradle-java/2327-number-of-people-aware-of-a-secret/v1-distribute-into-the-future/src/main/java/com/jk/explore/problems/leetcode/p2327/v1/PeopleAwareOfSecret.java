package com.jk.explore.problems.leetcode.p2327.v1;

import java.util.*;

public class PeopleAwareOfSecret {

    public int peopleAwareOfSecret(int n, int delay, int forget) {
        int mod = 1_000_000_007;
        long[] fresh = new long[n + 1];
        fresh[1] = 1;
        long know = 0;
        for (int day = 1; day <= n; day++) {
            for (int later = day + delay; later < day + forget && later <= n; later++)
                fresh[later] = (fresh[later] + fresh[day]) % mod;
            if (day + forget > n) know += fresh[day];
        }
        return (int) (know % mod);
    }
}
