package com.jk.explore.problems.leetcode.p1250.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GoodArrayTest {

    private final GoodArray solution = new GoodArray();

    @Test
    void examples() {
        assertTrue(solution.isGoodArray(new int[]{12, 5, 7, 23}));
        assertTrue(solution.isGoodArray(new int[]{29, 6, 10}));
        assertFalse(solution.isGoodArray(new int[]{3, 6}));
        assertTrue(solution.isGoodArray(new int[]{1}));
        assertTrue(solution.isGoodArray(new int[]{6, 10, 15}));
    }
}
