package com.jk.explore.problems.leetcode.p1797.v1;

import java.util.*;

public class AuthenticationManager {

    private final int timeToLive;
    private final MyHashMap<String, Integer> expiry = new MyHashMap<>();

    public AuthenticationManager(int timeToLive) {
        this.timeToLive = timeToLive;
    }

    public void generate(String tokenId, int currentTime) {
        expiry.put(tokenId, currentTime + timeToLive);
    }

    public void renew(String tokenId, int currentTime) {
        if (expiry.getOrDefault(tokenId, 0) > currentTime) generate(tokenId, currentTime);
    }

    public int countUnexpiredTokens(int currentTime) {
        int alive = 0;
        for (int e : expiry.values()) if (e > currentTime) alive++;
        return alive;
    }
}
