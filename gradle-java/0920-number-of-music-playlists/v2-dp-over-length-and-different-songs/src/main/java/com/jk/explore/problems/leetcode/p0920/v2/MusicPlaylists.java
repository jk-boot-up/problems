package com.jk.explore.problems.leetcode.p0920.v2;

import java.util.*;

public class MusicPlaylists {

    public int numMusicPlaylists(int n, int goal, int k) {
        long mod = 1_000_000_007;
        long[] ways = new long[n + 1];
        ways[0] = 1;
        for (int length = 1; length <= goal; length++) {
            for (int j = n; j > 0; j--)
                ways[j] = (ways[j - 1] * (n - j + 1) + ways[j] * Math.max(0, j - k)) % mod;
            ways[0] = 0;
        }
        return (int) ways[n];
    }
}
