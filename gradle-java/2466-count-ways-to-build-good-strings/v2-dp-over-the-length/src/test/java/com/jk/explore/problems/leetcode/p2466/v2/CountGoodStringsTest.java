package com.jk.explore.problems.leetcode.p2466.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountGoodStringsTest {

    private final CountGoodStrings solution = new CountGoodStrings();

    @Test
    void examples() {
        assertEquals(8, solution.countGoodStrings(3, 3, 1, 1));
        assertEquals(5, solution.countGoodStrings(2, 3, 1, 2));
        assertEquals(1, solution.countGoodStrings(4, 5, 4, 3));
    }
}
