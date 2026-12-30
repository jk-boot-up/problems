package com.jk.explore.problems.leetcode.p0950.v2;

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;

public class RevealCardsIncreasing {

    public int[] deckRevealedIncreasing(int[] deck) {
        Arrays.sort(deck);
        Deque<Integer> cards = new ArrayDeque<>();
        for (int i = deck.length - 1; i >= 0; i--) {
            if (!cards.isEmpty()) cards.addFirst(cards.removeLast());
            cards.addFirst(deck[i]);
        }
        int[] out = new int[deck.length];
        for (int i = 0; i < out.length; i++) out[i] = cards.removeFirst();
        return out;
    }
}
