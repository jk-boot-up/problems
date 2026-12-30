package com.jk.explore.problems.leetcode.p2115.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Deque;
import java.util.List;

public class RecipesFromSupplies {

    public List<String> findAllRecipes(String[] recipes, List<List<String>> ingredients, String[] supplies) {
        MyHashMap<String, List<Integer>> usedBy = new MyHashMap<>();
        int[] missing = new int[recipes.length];
        for (int i = 0; i < recipes.length; i++) {
            missing[i] = ingredients.get(i).size();
            for (String s : ingredients.get(i)) usedBy.computeIfAbsent(s, k -> new ArrayList<>()).add(i);
        }
        Deque<String> ready = new ArrayDeque<>(Arrays.asList(supplies));
        List<String> made = new ArrayList<>();
        while (!ready.isEmpty()) {
            for (int i : usedBy.getOrDefault(ready.poll(), List.of())) {
                if (--missing[i] > 0) continue;
                made.add(recipes[i]);
                ready.add(recipes[i]);
            }
        }
        return made;
    }
}
