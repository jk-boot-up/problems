package com.jk.explore.problems.leetcode.p2115.v1;

import java.util.ArrayList;
import java.util.List;

public class RecipesFromSupplies {

    public List<String> findAllRecipes(String[] recipes, List<List<String>> ingredients, String[] supplies) {
        MyHashSet<String> have = new MyHashSet<>();
        for (String s : supplies) have.add(s);
        List<String> made = new ArrayList<>();
        for (boolean changed = true; changed; ) {
            changed = false;
            for (int i = 0; i < recipes.length; i++) {
                if (have.contains(recipes[i])) continue;
                boolean all = true;
                for (String s : ingredients.get(i)) all &= have.contains(s);
                if (!all) continue;
                have.add(recipes[i]);
                made.add(recipes[i]);
                changed = true;
            }
        }
        return made;
    }
}
