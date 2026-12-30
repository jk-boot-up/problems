package com.jk.explore.problems.leetcode.p1797.v2;

import java.util.ArrayDeque;
import java.util.Deque;

public class AuthenticationManager {

    private record Entry(String id, int expiry) {}

    private final int timeToLive;
    private final MyHashMap<String, Integer> expiry = new MyHashMap<>();
    private final Deque<Entry> queue = new ArrayDeque<>();

    public AuthenticationManager(int timeToLive) {
        this.timeToLive = timeToLive;
    }

    public void generate(String tokenId, int currentTime) {
        expiry.put(tokenId, currentTime + timeToLive);
        queue.addLast(new Entry(tokenId, currentTime + timeToLive));
    }

    public void renew(String tokenId, int currentTime) {
        expire(currentTime);
        if (expiry.containsKey(tokenId)) generate(tokenId, currentTime);
    }

    public int countUnexpiredTokens(int currentTime) {
        expire(currentTime);
        return expiry.size();
    }

    private void expire(int now) {
        while (!queue.isEmpty() && queue.peekFirst().expiry() <= now) {
            Entry e = queue.pollFirst();
            if (expiry.getOrDefault(e.id(), 0) == e.expiry()) expiry.remove(e.id());
        }
    }
}
