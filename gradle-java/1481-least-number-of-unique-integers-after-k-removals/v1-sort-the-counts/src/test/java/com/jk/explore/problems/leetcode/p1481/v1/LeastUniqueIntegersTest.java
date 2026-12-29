package com.jk.explore.problems.leetcode.p1481.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LeastUniqueIntegersTest {

    private final LeastUniqueIntegers solution = new LeastUniqueIntegers();

    @Test
    void examples() {
        assertEquals(1, solution.findLeastNumOfUniqueInts(new int[]{5, 5, 4}, 1));
        assertEquals(2, solution.findLeastNumOfUniqueInts(new int[]{4, 3, 1, 1, 3, 3, 2}, 3));
        assertEquals(0, solution.findLeastNumOfUniqueInts(new int[]{1, 1}, 2));
        assertEquals(3, solution.findLeastNumOfUniqueInts(new int[]{1, 2, 3}, 0));
    }
}
