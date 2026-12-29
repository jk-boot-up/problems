package com.jk.explore.problems.leetcode.p0904.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FruitIntoBasketsTest {

    private final FruitIntoBaskets solution = new FruitIntoBaskets();

    @Test
    void examples() {
        assertEquals(3, solution.totalFruit(new int[]{1, 2, 1}));
        assertEquals(3, solution.totalFruit(new int[]{0, 1, 2, 2}));
        assertEquals(4, solution.totalFruit(new int[]{1, 2, 3, 2, 2}));
        assertEquals(5, solution.totalFruit(new int[]{3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4}));
    }
}
