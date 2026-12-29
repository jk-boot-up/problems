package com.jk.explore.problems.leetcode.p2327.v2;

import java.util.*;

public class PeopleAwareOfSecret {

    public int peopleAwareOfSecret(int n, int delay, int forget) {
        int mod = 1_000_000_007;
        long[] fresh = new long[n + 1];
        fresh[1] = 1;
        long sharing = 0, know = 0;
        for (int day = 2; day <= n; day++) {
            if (day > delay) sharing += fresh[day - delay];
            if (day > forget) sharing += mod - fresh[day - forget];
            fresh[day] = sharing %= mod;
        }
        for (int day = n - forget + 1; day <= n; day++) know += fresh[day];
        return (int) (know % mod);
    }
}
