package com.jk.explore.problems.leetcode.p1711.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GoodMealsTest {

    private final GoodMeals solution = new GoodMeals();

    @Test
    void examples() {
        assertEquals(4, solution.countPairs(new int[]{1, 3, 5, 7, 9}));
        assertEquals(15, solution.countPairs(new int[]{1, 1, 1, 3, 3, 3, 7}));
        assertEquals(1, solution.countPairs(new int[]{0, 1}));
        assertEquals(1, solution.countPairs(new int[]{1048576, 1048576}));
    }
}
