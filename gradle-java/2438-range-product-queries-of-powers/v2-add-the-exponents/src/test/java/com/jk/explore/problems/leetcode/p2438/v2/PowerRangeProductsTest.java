package com.jk.explore.problems.leetcode.p2438.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PowerRangeProductsTest {

    private final PowerRangeProducts solution = new PowerRangeProducts();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 4, 64}, solution.productQueries(15, new int[][]{{0, 1}, {2, 2}, {0, 3}}));
        assertArrayEquals(new int[]{2}, solution.productQueries(2, new int[][]{{0, 0}}));
        assertArrayEquals(new int[]{8}, solution.productQueries(9, new int[][]{{0, 1}}));
        assertArrayEquals(new int[]{162830473}, solution.productQueries(508562502, new int[][]{{0, 10}}));
    }
}
