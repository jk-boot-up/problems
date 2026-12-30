package com.jk.explore.problems.leetcode.p1268.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class SearchSuggestions {

    public List<List<String>> suggestedProducts(String[] products, String searchWord) {
        String[] sorted = products.clone();
        Arrays.sort(sorted);
        List<List<String>> out = new ArrayList<>();
        for (int length = 1; length <= searchWord.length(); length++) {
            String prefix = searchWord.substring(0, length);
            out.add(Arrays.stream(sorted).filter(p -> p.startsWith(prefix)).limit(3).toList());
        }
        return out;
    }
}
