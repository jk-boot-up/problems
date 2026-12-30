package com.jk.explore.problems.leetcode.p0488.v1;

import java.util.Arrays;

public class ZumaGame {

    private final MyHashMap<String, Integer> memo = new MyHashMap<>();

    public int findMinStep(String board, String hand) {
        char[] h = hand.toCharArray();
        Arrays.sort(h);
        int best = solve(board, new String(h));
        return best > hand.length() ? -1 : best;
    }

    private int solve(String board, String hand) {
        if (board.isEmpty()) return 0;
        if (hand.isEmpty()) return 100;
        String key = board + " " + hand;
        if (memo.containsKey(key)) return memo.get(key);
        int best = 100;
        for (int k = 0; k < hand.length(); k++) {
            if (k > 0 && hand.charAt(k) == hand.charAt(k - 1)) continue;
            String rest = hand.substring(0, k) + hand.substring(k + 1);
            for (int i = 0; i <= board.length(); i++)
                best = Math.min(best, 1 + solve(collapse(board.substring(0, i) + hand.charAt(k) + board.substring(i)), rest));
        }
        memo.put(key, best);
        return best;
    }

    private String collapse(String s) {
        for (int i = 0, j; i < s.length(); i = j) {
            for (j = i; j < s.length() && s.charAt(j) == s.charAt(i); ) j++;
            if (j - i >= 3) return collapse(s.substring(0, i) + s.substring(j));
        }
        return s;
    }
}
