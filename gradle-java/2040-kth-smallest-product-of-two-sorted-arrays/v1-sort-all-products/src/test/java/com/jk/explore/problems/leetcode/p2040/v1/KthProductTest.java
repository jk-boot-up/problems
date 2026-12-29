package com.jk.explore.problems.leetcode.p2040.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class KthProductTest {

    private final KthProduct solution = new KthProduct();

    @Test
    void examples() {
        assertEquals(8L, solution.kthSmallestProduct(new int[]{2, 5}, new int[]{3, 4}, 2));
        assertEquals(0L, solution.kthSmallestProduct(new int[]{-4, -2, 0, 3}, new int[]{2, 4}, 6));
        assertEquals(-6L, solution.kthSmallestProduct(new int[]{-2, -1, 0, 1, 2}, new int[]{-3, -1, 2, 4, 5}, 3));
        assertEquals(10000000000L, solution.kthSmallestProduct(new int[]{-100000, 100000}, new int[]{-100000, 100000}, 4));
    }
}
