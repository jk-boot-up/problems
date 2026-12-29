package com.jk.explore.problems.leetcode.p2939.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumXorProductTest {

    private final MaximumXorProduct solution = new MaximumXorProduct();

    @Test
    void examples() {
        assertEquals(98, solution.maximumXorProduct(12, 5, 4));
        assertEquals(930, solution.maximumXorProduct(6, 7, 5));
        assertEquals(12, solution.maximumXorProduct(1, 6, 3));
        assertEquals(30, solution.maximumXorProduct(5, 6, 0));
    }
}
