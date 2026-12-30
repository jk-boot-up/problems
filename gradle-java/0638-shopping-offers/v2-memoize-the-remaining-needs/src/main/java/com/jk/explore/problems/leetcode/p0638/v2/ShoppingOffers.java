package com.jk.explore.problems.leetcode.p0638.v2;

import java.util.ArrayList;
import java.util.List;

public class ShoppingOffers {

    private MyHashMap<List<Integer>, Integer> memo;

    public int shoppingOffers(List<Integer> price, List<List<Integer>> special, List<Integer> needs) {
        memo = new MyHashMap<>();
        return cheapest(price, special, needs);
    }

    private int cheapest(List<Integer> price, List<List<Integer>> special, List<Integer> needs) {
        Integer known = memo.get(needs);
        if (known != null) return known;
        int best = 0, n = needs.size();
        for (int i = 0; i < n; i++) best += needs.get(i) * price.get(i);
        for (List<Integer> offer : special) {
            List<Integer> rest = new ArrayList<>();
            for (int i = 0; i < n && needs.get(i) >= offer.get(i); i++) rest.add(needs.get(i) - offer.get(i));
            if (rest.size() == n) best = Math.min(best, offer.get(n) + cheapest(price, special, rest));
        }
        memo.put(needs, best);
        return best;
    }
}
