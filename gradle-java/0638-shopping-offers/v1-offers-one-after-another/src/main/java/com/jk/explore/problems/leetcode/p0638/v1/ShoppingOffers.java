package com.jk.explore.problems.leetcode.p0638.v1;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class ShoppingOffers {

    public int shoppingOffers(List<Integer> price, List<List<Integer>> special, List<Integer> needs) {
        return buy(price, special, new ArrayList<>(needs), 0);
    }

    private int buy(List<Integer> price, List<List<Integer>> special, List<Integer> needs, int from) {
        int best = 0, n = needs.size();
        for (int i = 0; i < n; i++) best += needs.get(i) * price.get(i);
        for (int k = from; k < special.size(); k++) {
            List<Integer> offer = special.get(k), rest = new ArrayList<>();
            for (int i = 0; i < n; i++) rest.add(needs.get(i) - offer.get(i));
            if (Collections.min(rest) >= 0) best = Math.min(best, offer.get(n) + buy(price, special, rest, k));
        }
        return best;
    }
}
