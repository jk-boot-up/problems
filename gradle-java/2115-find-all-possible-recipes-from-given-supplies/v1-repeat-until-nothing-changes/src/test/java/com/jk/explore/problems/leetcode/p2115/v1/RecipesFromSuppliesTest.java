package com.jk.explore.problems.leetcode.p2115.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class RecipesFromSuppliesTest {

    private final RecipesFromSupplies solution = new RecipesFromSupplies();

    private List<String> solve(String[] r, List<List<String>> i, String... s) {
        List<String> out = new ArrayList<>(solution.findAllRecipes(r, i, s));
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of("bread"), solve(new String[]{"bread"}, List.of(List.of("yeast","flour")), "yeast","flour","corn"));
        assertEquals(List.of("bread","burger","sandwich"), solve(new String[]{"bread","sandwich","burger"}, List.of(List.of("yeast","flour"), List.of("bread","meat"), List.of("sandwich","meat","bread")), "yeast","flour","meat"));
        assertEquals(List.of(), solve(new String[]{"a","b"}, List.of(List.of("b"), List.of("a")), "c"));
        assertEquals(List.of("a"), solve(new String[]{"a","b"}, List.of(List.of("c"), List.of("a","d")), "c"));
    }
}
